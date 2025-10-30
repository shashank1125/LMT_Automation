from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse, JSONResponse
from typing import Optional
from pathlib import Path
from app.core import run_automation
from app.api_status_matrix import log_start, log_success, log_failure, get_status

app = FastAPI()

@app.post('/start-automation')
def start_automation(excel_path: str, soc_ip: str):
    log_start('start-automation')
    screenshots_dir = Path('screenshots')
    screenshots_dir.mkdir(exist_ok=True)
    try:
        run_automation(Path(excel_path), soc_ip, Path('output.xlsx'), screenshots_dir)
        log_success('start-automation')
        return {"status": "completed", "output_excel": "output.xlsx"}
    except Exception as e:
        log_failure('start-automation', str(e))
        return JSONResponse(status_code=500, content={"status": "failed", "error": str(e)})

@app.post('/upload-excel')
def upload_excel(file: UploadFile = File(...)):
    log_start('upload-excel')
    file_path = Path('input.xlsx')
    try:
        with open(file_path, 'wb') as out_file:
            out_file.write(file.file.read())
        log_success('upload-excel')
        return {"status": "uploaded", "saved_as": str(file_path)}
    except Exception as e:
        log_failure('upload-excel', str(e))
        return JSONResponse(status_code=500, content={"status": "failed", "error": str(e)})

@app.get('/download-excel')
def download_excel():
    log_start('download-excel')
    try:
        log_success('download-excel')
        return FileResponse('output.xlsx')
    except Exception as e:
        log_failure('download-excel', str(e))
        return JSONResponse(status_code=404, content={"status": "failed", "error": str(e)})

@app.get('/status')
def get_status_api():
    return JSONResponse(get_status())
