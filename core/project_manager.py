"""Project Manager - Handle project creation and metadata"""

import logging
import json
from pathlib import Path
from typing import Optional, Dict, Any
from dataclasses import dataclass, asdict
from datetime import datetime

logger = logging.getLogger('RecorderStudio')

@dataclass
class ProjectMetadata:
    """Project metadata"""
    title: str
    description: str = ""
    tags: list = None
    category: str = ""
    duration: int = 0
    resolution: str = "1920x1080"
    aspect_ratio: str = "16:9"
    fps: int = 30
    camera_used: str = ""
    audio_devices: list = None
    created: str = ""
    modified: str = ""
    
    def __post_init__(self):
        if self.tags is None:
            self.tags = []
        if self.audio_devices is None:
            self.audio_devices = []
        if not self.created:
            self.created = datetime.now().isoformat()
        if not self.modified:
            self.modified = datetime.now().isoformat()

class ProjectManager:
    """Manage recording projects"""
    
    def __init__(self, base_folder: Path):
        self.base_folder = Path(base_folder)
        self.base_folder.mkdir(parents=True, exist_ok=True)
        self.current_project: Optional[Path] = None
        self.metadata: Optional[ProjectMetadata] = None
        
    def create_project(self, title: str, resolution: str = "1920x1080",
                      fps: int = 30, aspect_ratio: str = "16:9") -> Optional[Path]:
        """Create new project folder"""
        try:
            from core.utils import get_timestamp
            
            # Create project folder
            timestamp = get_timestamp()
            project_name = f"{title}_{timestamp}" if title else f"Recording_{timestamp}"
            project_path = self.base_folder / project_name
            project_path.mkdir(parents=True, exist_ok=True)
            
            # Create subdirectories
            (project_path / 'logs').mkdir(exist_ok=True)
            (project_path / 'thumbnails').mkdir(exist_ok=True)
            
            # Initialize metadata
            self.metadata = ProjectMetadata(
                title=title,
                resolution=resolution,
                fps=fps,
                aspect_ratio=aspect_ratio,
                created=datetime.now().isoformat()
            )
            self.current_project = project_path
            
            logger.info(f"Project created: {project_path}")
            return project_path
        except Exception as e:
            logger.error(f"Failed to create project: {e}")
            return None
    
    def save_metadata(self, metadata: Optional[ProjectMetadata] = None) -> bool:
        """Save project metadata to file"""
        try:
            if metadata:
                self.metadata = metadata
            
            if not self.current_project or not self.metadata:
                logger.error("No project or metadata to save")
                return False
            
            metadata_file = self.current_project / 'metadata.json'
            self.metadata.modified = datetime.now().isoformat()
            
            with open(metadata_file, 'w') as f:
                json.dump(asdict(self.metadata), f, indent=2)
            
            logger.info(f"Metadata saved to {metadata_file}")
            return True
        except Exception as e:
            logger.error(f"Failed to save metadata: {e}")
            return False
    
    def load_metadata(self, project_path: Path) -> Optional[ProjectMetadata]:
        """Load project metadata from file"""
        try:
            metadata_file = project_path / 'metadata.json'
            if metadata_file.exists():
                with open(metadata_file, 'r') as f:
                    data = json.load(f)
                self.metadata = ProjectMetadata(**data)
                self.current_project = project_path
                return self.metadata
            return None
        except Exception as e:
            logger.error(f"Failed to load metadata: {e}")
            return None
    
    def save_notes(self, notes: str) -> bool:
        """Save project notes"""
        try:
            if not self.current_project:
                logger.error("No current project")
                return False
            
            notes_file = self.current_project / 'notes.md'
            with open(notes_file, 'w') as f:
                f.write(notes)
            
            logger.info(f"Notes saved to {notes_file}")
            return True
        except Exception as e:
            logger.error(f"Failed to save notes: {e}")
            return False
    
    def list_projects(self) -> list:
        """List all projects"""
        try:
            projects = [p for p in self.base_folder.iterdir() if p.is_dir()]
            logger.info(f"Found {len(projects)} project(s)")
            return projects
        except Exception as e:
            logger.error(f"Failed to list projects: {e}")
            return []
    
    def delete_project(self, project_path: Path) -> bool:
        """Delete project folder"""
        try:
            import shutil
            shutil.rmtree(project_path)
            logger.info(f"Project deleted: {project_path}")
            return True
        except Exception as e:
            logger.error(f"Failed to delete project: {e}")
            return False
