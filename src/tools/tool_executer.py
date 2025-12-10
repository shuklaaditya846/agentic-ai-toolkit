import os
import json
import subprocess
import shutil
from pathlib import Path
from typing import Dict, Any, List
import glob
import sqlite3
import base64
from datetime import datetime

class ToolExecutor:
    """Implements all the tool methods for the AI agent"""
    
    # File System Operations
    @staticmethod
    def read_file(file_path: str, encoding: str = "utf-8") -> Dict[str, Any]:
        """Read the contents of a file"""
        try:
            with open(file_path, 'r', encoding=encoding) as f:
                content = f.read()
            return {
                "success": True,
                "content": content,
                "file_path": file_path
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    @staticmethod
    def write_file(file_path: str, content: str, mode: str = "overwrite") -> Dict[str, Any]:
        """Write content to a file"""
        try:
            write_mode = 'w' if mode == "overwrite" else 'a'
            # Create directories if they don't exist
            os.makedirs(os.path.dirname(file_path) or '.', exist_ok=True)
            with open(file_path, write_mode, encoding='utf-8') as f:
                f.write(content)
            return {
                "success": True,
                "file_path": file_path,
                "bytes_written": len(content)
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    @staticmethod
    def list_directory(directory_path: str, recursive: bool = False, 
                      include_hidden: bool = False) -> Dict[str, Any]:
        """List files and directories"""
        try:
            if recursive:
                items = []
                for root, dirs, files in os.walk(directory_path):
                    if not include_hidden:
                        # Filter hidden directories
                        dirs[:] = [d for d in dirs if not d.startswith('.')]
                        files = [f for f in files if not f.startswith('.')]
                    
                    for d in dirs:
                        items.append({
                            "type": "directory",
                            "path": os.path.join(root, d),
                            "name": d
                        })
                    for f in files:
                        full_path = os.path.join(root, f)
                        items.append({
                            "type": "file",
                            "path": full_path,
                            "name": f,
                            "size": os.path.getsize(full_path)
                        })
            else:
                items = []
                for item in os.listdir(directory_path):
                    if not include_hidden and item.startswith('.'):
                        continue
                    
                    full_path = os.path.join(directory_path, item)
                    item_type = "directory" if os.path.isdir(full_path) else "file"
                    item_data = {
                        "type": item_type,
                        "path": full_path,
                        "name": item
                    }
                    if item_type == "file":
                        item_data["size"] = os.path.getsize(full_path)
                    items.append(item_data)
            
            return {
                "success": True,
                "directory": directory_path,
                "items": items,
                "count": len(items)
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    @staticmethod
    def search_files(directory_path: str, pattern: str, 
                    recursive: bool = True) -> Dict[str, Any]:
        """Search for files matching a pattern"""
        try:
            search_pattern = os.path.join(directory_path, '**' if recursive else '', pattern)
            matches = glob.glob(search_pattern, recursive=recursive)
            
            files = []
            for match in matches:
                if os.path.isfile(match):
                    files.append({
                        "path": match,
                        "name": os.path.basename(match),
                        "size": os.path.getsize(match)
                    })
            
            return {
                "success": True,
                "pattern": pattern,
                "matches": files,
                "count": len(files)
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    @staticmethod
    def delete_file(file_path: str, confirm: bool = False) -> Dict[str, Any]:
        """Delete a file"""
        if not confirm:
            return {
                "success": False,
                "error": "Deletion requires confirmation (set confirm=True)"
            }
        
        try:
            os.remove(file_path)
            return {
                "success": True,
                "deleted": file_path
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    @staticmethod
    def create_directory(directory_path: str, parents: bool = True) -> Dict[str, Any]:
        """Create a new directory"""
        try:
            os.makedirs(directory_path, exist_ok=parents)
            return {
                "success": True,
                "directory": directory_path
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    # Code Execution
    @staticmethod
    def execute_python(code: str, timeout: int = 30) -> Dict[str, Any]:
        """Execute Python code"""
        try:
            result = subprocess.run(
                ['python', '-c', code],
                capture_output=True,
                text=True,
                timeout=timeout
            )
            return {
                "success": result.returncode == 0,
                "stdout": result.stdout,
                "stderr": result.stderr,
                "return_code": result.returncode
            }
        except subprocess.TimeoutExpired:
            return {"success": False, "error": f"Execution timed out after {timeout} seconds"}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    @staticmethod
    def execute_javascript(code: str, timeout: int = 30) -> Dict[str, Any]:
        """Execute JavaScript code using Node.js"""
        try:
            result = subprocess.run(
                ['node', '-e', code],
                capture_output=True,
                text=True,
                timeout=timeout
            )
            return {
                "success": result.returncode == 0,
                "stdout": result.stdout,
                "stderr": result.stderr,
                "return_code": result.returncode
            }
        except subprocess.TimeoutExpired:
            return {"success": False, "error": f"Execution timed out after {timeout} seconds"}
        except FileNotFoundError:
            return {"success": False, "error": "Node.js not found. Please install Node.js"}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    @staticmethod
    def execute_shell_command(command: str, working_directory: str = None, 
                             timeout: int = 60) -> Dict[str, Any]:
        """Execute a shell command"""
        try:
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                timeout=timeout,
                cwd=working_directory
            )
            return {
                "success": result.returncode == 0,
                "stdout": result.stdout,
                "stderr": result.stderr,
                "return_code": result.returncode
            }
        except subprocess.TimeoutExpired:
            return {"success": False, "error": f"Command timed out after {timeout} seconds"}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    # Git Integration
    @staticmethod
    def git_status(repo_path: str) -> Dict[str, Any]:
        """Get git repository status"""
        try:
            result = subprocess.run(
                ['git', 'status', '--porcelain'],
                cwd=repo_path,
                capture_output=True,
                text=True
            )
            return {
                "success": result.returncode == 0,
                "status": result.stdout,
                "is_clean": len(result.stdout.strip()) == 0
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    @staticmethod
    def git_commit(repo_path: str, message: str, files: List[str] = None) -> Dict[str, Any]:
        """Commit changes to git repository"""
        try:
            # Add files
            if files:
                for file in files:
                    subprocess.run(['git', 'add', file], cwd=repo_path, check=True)
            else:
                subprocess.run(['git', 'add', '-A'], cwd=repo_path, check=True)
            
            # Commit
            result = subprocess.run(
                ['git', 'commit', '-m', message],
                cwd=repo_path,
                capture_output=True,
                text=True
            )
            return {
                "success": result.returncode == 0,
                "message": message,
                "output": result.stdout
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    @staticmethod
    def git_diff(repo_path: str, file_path: str = None, staged: bool = False) -> Dict[str, Any]:
        """Show git diff"""
        try:
            cmd = ['git', 'diff']
            if staged:
                cmd.append('--staged')
            if file_path:
                cmd.append(file_path)
            
            result = subprocess.run(
                cmd,
                cwd=repo_path,
                capture_output=True,
                text=True
            )
            return {
                "success": True,
                "diff": result.stdout
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    @staticmethod
    def git_branch(repo_path: str, action: str, branch_name: str = None) -> Dict[str, Any]:
        """Manage git branches"""
        try:
            if action == "list":
                result = subprocess.run(
                    ['git', 'branch', '-a'],
                    cwd=repo_path,
                    capture_output=True,
                    text=True
                )
                branches = [line.strip().replace('* ', '') for line in result.stdout.split('\n') if line.strip()]
                return {"success": True, "branches": branches}
            
            elif action == "create":
                result = subprocess.run(
                    ['git', 'branch', branch_name],
                    cwd=repo_path,
                    capture_output=True,
                    text=True
                )
                return {"success": result.returncode == 0, "branch": branch_name}
            
            elif action == "switch":
                result = subprocess.run(
                    ['git', 'checkout', branch_name],
                    cwd=repo_path,
                    capture_output=True,
                    text=True
                )
                return {"success": result.returncode == 0, "branch": branch_name}
            
            elif action == "delete":
                result = subprocess.run(
                    ['git', 'branch', '-d', branch_name],
                    cwd=repo_path,
                    capture_output=True,
                    text=True
                )
                return {"success": result.returncode == 0, "deleted": branch_name}
            
            return {"success": False, "error": "Invalid action"}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    # Database Operations
    @staticmethod
    def query_sqlite(database_path: str, query: str, parameters: List[Any] = None) -> Dict[str, Any]:
        """Execute SQLite query"""
        try:
            conn = sqlite3.connect(database_path)
            conn.row_factory = sqlite3.Row  # This enables column access by name
            cursor = conn.cursor()
            
            if parameters:
                cursor.execute(query, parameters)
            else:
                cursor.execute(query)
            
            # Fetch results for SELECT queries
            if query.strip().upper().startswith('SELECT'):
                rows = cursor.fetchall()
                results = [dict(row) for row in rows]
                conn.close()
                return {
                    "success": True,
                    "rows": results,
                    "row_count": len(results)
                }
            else:
                # For INSERT, UPDATE, DELETE
                conn.commit()
                affected = cursor.rowcount
                conn.close()
                return {
                    "success": True,
                    "affected_rows": affected
                }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    # Local Search
    @staticmethod
    def search_file_content(directory_path: str, search_term: str, 
                           file_pattern: str = "*", case_sensitive: bool = False,
                           recursive: bool = True) -> Dict[str, Any]:
        """Search for text content within files"""
        try:
            search_pattern = os.path.join(directory_path, '**' if recursive else '', file_pattern)
            files = glob.glob(search_pattern, recursive=recursive)
            
            matches = []
            for file_path in files:
                if not os.path.isfile(file_path):
                    continue
                
                try:
                    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                        for line_num, line in enumerate(f, 1):
                            line_to_check = line if case_sensitive else line.lower()
                            term_to_check = search_term if case_sensitive else search_term.lower()
                            
                            if term_to_check in line_to_check:
                                matches.append({
                                    "file": file_path,
                                    "line_number": line_num,
                                    "line_content": line.strip()
                                })
                except:
                    continue  # Skip files that can't be read
            
            return {
                "success": True,
                "search_term": search_term,
                "matches": matches,
                "match_count": len(matches)
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    # System Information
    @staticmethod
    def get_system_info(info_type: str) -> Dict[str, Any]:
        """Get system information"""
        try:
            import platform
            import psutil
            
            info = {}
            
            if info_type in ["cpu", "all"]:
                info["cpu"] = {
                    "percent": psutil.cpu_percent(interval=1),
                    "count": psutil.cpu_count(),
                    "architecture": platform.machine()
                }
            
            if info_type in ["memory", "all"]:
                mem = psutil.virtual_memory()
                info["memory"] = {
                    "total": mem.total,
                    "available": mem.available,
                    "percent": mem.percent,
                    "used": mem.used
                }
            
            if info_type in ["disk", "all"]:
                disk = psutil.disk_usage('/')
                info["disk"] = {
                    "total": disk.total,
                    "used": disk.used,
                    "free": disk.free,
                    "percent": disk.percent
                }
            
            if info_type in ["os", "all"]:
                info["os"] = {
                    "system": platform.system(),
                    "release": platform.release(),
                    "version": platform.version(),
                    "machine": platform.machine(),
                    "processor": platform.processor()
                }
            
            if info_type in ["network", "all"]:
                net = psutil.net_io_counters()
                info["network"] = {
                    "bytes_sent": net.bytes_sent,
                    "bytes_recv": net.bytes_recv,
                    "packets_sent": net.packets_sent,
                    "packets_recv": net.packets_recv
                }
            
            return {"success": True, "info": info}
        except ImportError:
            return {"success": False, "error": "psutil library not installed. Run: pip install psutil"}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    # HTTP Requests
    @staticmethod
    def http_request(url: str, method: str, headers: Dict[str, str] = None,
                    body: str = None, timeout: int = 30) -> Dict[str, Any]:
        """Make HTTP request"""
        try:
            import requests
            
            kwargs = {
                "timeout": timeout,
                "headers": headers or {}
            }
            
            if body and method in ["POST", "PUT", "PATCH"]:
                kwargs["data"] = body
            
            response = requests.request(method, url, **kwargs)
            
            return {
                "success": True,
                "status_code": response.status_code,
                "headers": dict(response.headers),
                "body": response.text,
                "ok": response.ok
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    # Task Management
    @staticmethod
    def manage_todo(todo_file_path: str, action: str, task: str = None,
                   task_id: int = None, priority: str = None) -> Dict[str, Any]:
        """Manage todo items"""
        try:
            # Ensure file exists
            if not os.path.exists(todo_file_path):
                Path(todo_file_path).touch()
            
            if action == "list":
                with open(todo_file_path, 'r') as f:
                    tasks = [{"id": i+1, "task": line.strip()} 
                            for i, line in enumerate(f) if line.strip()]
                return {"success": True, "tasks": tasks}
            
            elif action == "add":
                prefix = f"[{priority.upper()}] " if priority else ""
                with open(todo_file_path, 'a') as f:
                    f.write(f"{prefix}{task}\n")
                return {"success": True, "task": task}
            
            elif action == "complete":
                with open(todo_file_path, 'r') as f:
                    tasks = f.readlines()
                if 0 < task_id <= len(tasks):
                    tasks[task_id - 1] = f"[DONE] {tasks[task_id - 1]}"
                    with open(todo_file_path, 'w') as f:
                        f.writelines(tasks)
                    return {"success": True, "completed": task_id}
                return {"success": False, "error": "Invalid task ID"}
            
            elif action == "delete":
                with open(todo_file_path, 'r') as f:
                    tasks = f.readlines()
                if 0 < task_id <= len(tasks):
                    deleted_task = tasks.pop(task_id - 1)
                    with open(todo_file_path, 'w') as f:
                        f.writelines(tasks)
                    return {"success": True, "deleted": deleted_task.strip()}
                return {"success": False, "error": "Invalid task ID"}
            
            return {"success": False, "error": "Invalid action"}
        except Exception as e:
            return {"success": False, "error": str(e)}