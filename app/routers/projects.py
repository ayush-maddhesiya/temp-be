import os
import re
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from app.models.schemas import SaveProjectRequest
from app.services.auth_service import verify_token
from app.services.db_service import save_project_metadata
from app.services.file_service import write_files_recursive
from app.core.config import settings

router = APIRouter()

@router.post("/save-project")
async def save_project(req: SaveProjectRequest, user_id: int = Depends(verify_token)):
    try:
        timestamp = datetime.now().isoformat().replace(":", "-").replace(".", "-")
        sanitized_name = re.sub(r'[^a-z0-9-_]', '_', req.projectName, flags=re.IGNORECASE)
        project_dir = os.path.join(settings.PROJECTS_DIR, f"{sanitized_name}_{timestamp}")

        os.makedirs(project_dir, exist_ok=True)
        
        # Offload file writing logic
        write_files_recursive(req.files, project_dir)

        save_project_metadata(user_id, req.projectName, project_dir)

        return {"success": True, "path": project_dir}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))