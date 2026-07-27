"""GitHub Sync - Git and GitHub integration"""

import logging
import subprocess
from pathlib import Path
from typing import Optional
from git import Repo
from git.exc import InvalidGitRepositoryError, GitCommandError

logger = logging.getLogger('RecorderStudio')

class GitHubSync:
    """Manage Git and GitHub operations"""
    
    def __init__(self, repo_path: Optional[Path] = None):
        self.repo_path = repo_path
        self.repo: Optional[Repo] = None
        self.username = ""
        self.token = ""
        
    def initialize(self, repo_url: str, username: str = "", token: str = "") -> bool:
        """Initialize Git repository"""
        try:
            if not self.repo_path:
                self.repo_path = Path.cwd()
            
            # Try to open existing repo
            try:
                self.repo = Repo(self.repo_path)
                logger.info(f"Opened existing repository: {self.repo_path}")
            except InvalidGitRepositoryError:
                # Clone new repo
                if repo_url:
                    self.repo = Repo.clone_from(repo_url, self.repo_path)
                    logger.info(f"Cloned repository: {repo_url}")
                else:
                    logger.error("No repository URL provided for initialization")
                    return False
            
            self.username = username
            self.token = token
            return True
        except Exception as e:
            logger.error(f"Failed to initialize repository: {e}")
            return False
    
    def push(self, message: str, branch: str = "main") -> bool:
        """Push commits to GitHub"""
        try:
            if not self.repo:
                logger.error("No repository initialized")
                return False
            
            # Add all changes
            self.repo.index.add(A=True)
            
            # Commit
            if self.repo.index.diff("HEAD"):
                self.repo.index.commit(message)
                logger.info(f"Committed: {message}")
            
            # Push
            origin = self.repo.remote('origin')
            origin.push(branch)
            logger.info(f"Pushed to {branch}")
            return True
        except GitCommandError as e:
            logger.error(f"Git push failed: {e}")
            return False
        except Exception as e:
            logger.error(f"Failed to push: {e}")
            return False
    
    def pull(self, branch: str = "main") -> bool:
        """Pull from GitHub"""
        try:
            if not self.repo:
                logger.error("No repository initialized")
                return False
            
            origin = self.repo.remote('origin')
            origin.pull(branch)
            logger.info(f"Pulled from {branch}")
            return True
        except Exception as e:
            logger.error(f"Failed to pull: {e}")
            return False
    
    def get_status(self) -> dict:
        """Get repository status"""
        try:
            if not self.repo:
                return {'status': 'not_initialized'}
            
            return {
                'status': 'clean' if not self.repo.is_dirty() else 'dirty',
                'branch': self.repo.active_branch.name,
                'untracked': self.repo.untracked_files,
                'modified': [item[0] for item in self.repo.index.diff(None)],
            }
        except Exception as e:
            logger.error(f"Failed to get status: {e}")
            return {'status': 'error', 'error': str(e)}
