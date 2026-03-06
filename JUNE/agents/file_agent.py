import os
import shutil
import asyncio

class FileAgent:
    async def execute(self, action: str, **kwargs):
        if action == "read":
            return await self.read_file(kwargs.get("path"))
        elif action == "write":
            return await self.write_file(kwargs.get("path"), kwargs.get("content"))
        elif action == "list":
            return await self.list_files(kwargs.get("path", "."))
        elif action == "delete":
            return await self.delete_file(kwargs.get("path"))
        return "Unknown action"

    async def read_file(self, path: str):
        try:
            return await asyncio.to_thread(self._read_file_sync, path)
        except FileNotFoundError:
            return f"File not found: {path}"
        except Exception as e:
            return f"Error reading file: {e}"

    def _read_file_sync(self, path: str):
        with open(path, "r", encoding="utf-8") as f:
            return f.read()

    async def write_file(self, path: str, content: str):
        try:
            return await asyncio.to_thread(self._write_file_sync, path, content)
        except Exception as e:
            return f"Error writing file: {e}"

    def _write_file_sync(self, path: str, content: str):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        return f"File written to {path}"

    async def list_files(self, path: str):
        try:
            return await asyncio.to_thread(self._list_files_sync, path)
        except Exception as e:
            return f"Error listing files: {e}"

    def _list_files_sync(self, path: str):
        files = []
        for root, dirs, filenames in os.walk(path):
            for filename in filenames:
                files.append(os.path.join(root, filename))
            if len(files) > 100: # Limit list size for LLM context
                break
        return "\n".join(files[:100])

    async def delete_file(self, path: str):
        try:
            return await asyncio.to_thread(self._delete_file_sync, path)
        except Exception as e:
            return f"Error deleting file: {e}"

    def _delete_file_sync(self, path: str):
        if os.path.isfile(path):
            os.remove(path)
        elif os.path.isdir(path):
            shutil.rmtree(path)
        return f"Deleted {path}"
