import unittest
import asyncio
import os
import sys

# Add JUNE to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from agents.file_agent import FileAgent

class TestFileAgentAsync(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.agent = FileAgent()
        self.test_dir = "test_async_dir"
        self.test_file = os.path.join(self.test_dir, "test.txt")
        os.makedirs(self.test_dir, exist_ok=True)

    def tearDown(self):
        if os.path.exists(self.test_dir):
            import shutil
            shutil.rmtree(self.test_dir)

    async def test_read_write_delete(self):
        content = "Hello Async!"

        # Test write
        write_result = await self.agent.execute("write", path=self.test_file, content=content)
        self.assertIn("File written to", write_result)
        self.assertTrue(os.path.exists(self.test_file))

        # Test read
        read_result = await self.agent.execute("read", path=self.test_file)
        self.assertEqual(read_result, content)

        # Test list
        list_result = await self.agent.execute("list", path=self.test_dir)
        self.assertIn("test.txt", list_result)

        # Test delete
        delete_result = await self.agent.execute("delete", path=self.test_file)
        self.assertIn("Deleted", delete_result)
        self.assertFalse(os.path.exists(self.test_file))

    async def test_read_non_existent(self):
        result = await self.agent.read_file("non_existent.txt")
        self.assertIn("File not found", result)

if __name__ == '__main__':
    unittest.main()
