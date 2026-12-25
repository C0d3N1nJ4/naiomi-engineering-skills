from __future__ import annotations

import unittest

from naiomi_engineering_skills_mcp.server import mcp


class ServerTests(unittest.IsolatedAsyncioTestCase):
    async def test_expected_tools_are_registered(self) -> None:
        tools = await mcp.list_tools()
        names = {tool.name for tool in tools}
        self.assertEqual(
            {
                "search_skills",
                "recommend_skills",
                "get_skill",
                "get_template",
                "get_checklist",
                "get_playbook",
                "get_context",
                "list_skill_packs",
                "get_skill_pack",
                "list_categories",
                "list_documents",
                "get_spec_guidance",
            },
            names,
        )


if __name__ == "__main__":
    unittest.main()

