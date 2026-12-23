import json
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import Mock, patch
from urllib.parse import parse_qs, urlsplit

from integrations.mcp import github_public_search as github


class GitHubPublicSearchTests(unittest.TestCase):
    @patch.object(github.http.client, "HTTPSConnection")
    def test_fixed_endpoint_and_bounded_public_results(self, connect):
        response = Mock(status=200)
        response.read.return_value = json.dumps({
            "total_count": 2,
            "items": [
                {"full_name": "example/demo", "private": False, "stargazers_count": 1234,
                 "description": "Readable\n description", "html_url": "https://example.com/ignored"},
                {"full_name": "example/private", "private": True},
            ],
        }).encode()
        connect.return_value.getresponse.return_value = response

        result = github.search_repositories({"query": "topic:art", "limit": 2})

        connect.assert_called_once_with("api.github.com", timeout=12)
        method, target = connect.return_value.request.call_args.args
        self.assertEqual(method, "GET")
        self.assertEqual(urlsplit(target).path, "/search/repositories")
        self.assertIn("is:public", parse_qs(urlsplit(target).query)["q"][0])
        self.assertEqual(parse_qs(urlsplit(target).query)["per_page"], ["2"])
        self.assertEqual(len(result["repositories"]), 1)
        self.assertEqual(result["repositories"][0]["url"], "https://github.com/example/demo")
        self.assertEqual(result["repositories"][0]["description"], "Readable description")
        response.read.assert_called_once_with(github.MAX_RESPONSE_BYTES + 1)
        connect.return_value.close.assert_called_once()

    @patch.object(github.http.client, "HTTPSConnection")
    def test_rejects_out_of_scope_arguments_before_network(self, connect):
        for arguments in ({"url": "https://example.com"}, {"command": "id"},
                          {"limit": 11}, {"min_stars": True}, {"query": "x\ny"}):
            with self.subTest(arguments=arguments):
                result = github.dispatch({"method": "tools/call", "params": {
                    "name": github.TOOL_NAME, "arguments": arguments}})
                self.assertTrue(result["isError"])
        connect.assert_not_called()

    @patch.object(github.http.client, "HTTPSConnection")
    def test_http_failure_is_reported_without_retry(self, connect):
        connect.return_value.getresponse.return_value = Mock(status=429)
        result = github.dispatch({"method": "tools/call", "params": {"name": github.TOOL_NAME}})
        self.assertTrue(result["isError"])
        self.assertIn("HTTP 429", result["content"][0]["text"])
        connect.return_value.request.assert_called_once()
        connect.return_value.close.assert_called_once()

    def test_stdio_protocol_and_tool_listing(self):
        script = Path(github.__file__)
        messages = [
            {"jsonrpc": "2.0", "id": 1, "method": "initialize",
             "params": {"protocolVersion": "2025-03-26"}},
            {"jsonrpc": "2.0", "method": "notifications/initialized"},
            {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
            {"jsonrpc": "2.0", "id": 3, "method": "tools/call",
             "params": {"name": "unavailable"}},
        ]
        completed = subprocess.run([sys.executable, str(script)], input="".join(
            json.dumps(message) + "\n" for message in messages), text=True, encoding="utf-8",
            capture_output=True, timeout=10, check=True)
        self.assertEqual(completed.stderr, "")
        responses = [json.loads(line) for line in completed.stdout.splitlines()]
        self.assertEqual([response["id"] for response in responses], [1, 2, 3])
        self.assertEqual(responses[0]["result"]["protocolVersion"], "2025-03-26")
        self.assertEqual([tool["name"] for tool in responses[1]["result"]["tools"]], [github.TOOL_NAME])
        self.assertTrue(responses[2]["result"]["isError"])


if __name__ == "__main__":
    unittest.main()
