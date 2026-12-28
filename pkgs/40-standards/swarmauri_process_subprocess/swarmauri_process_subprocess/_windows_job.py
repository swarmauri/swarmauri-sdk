"""Keep the entire Windows process tree under one cancellation handle."""

import ctypes
import os
import subprocess
from _winapi import GetModuleFileName
from ctypes import wintypes

_kernel = ctypes.WinDLL("kernel32", use_last_error=True)
_create = _kernel.CreateJobObjectW
_create.restype = wintypes.HANDLE
_create.argtypes = [wintypes.LPVOID, wintypes.LPCWSTR]
_assign = _kernel.AssignProcessToJobObject
_assign.argtypes = [wintypes.HANDLE, wintypes.HANDLE]
_assign.restype = wintypes.BOOL
_terminate = _kernel.TerminateJobObject
_terminate.argtypes = [wintypes.HANDLE, wintypes.UINT]
_terminate.restype = wintypes.BOOL
_close = _kernel.CloseHandle
_close.argtypes = [wintypes.HANDLE]
_close.restype = wintypes.BOOL

# Run a fixed isolated launcher from the current Python installation. The
# requested executable cannot start until its parent belongs to the job.
_LAUNCH = """
import os, subprocess, sys
if os.read(0, 1) != b"1":
    sys.exit(1)
sys.exit(subprocess.call(
    sys.argv[2:], executable=sys.argv[1],
    stdin=sys.stdin, stdout=sys.stdout, stderr=sys.stderr,
))
"""


def start_job(request, executable: str):
    job = _create(None, None)
    if not job:
        raise ctypes.WinError(ctypes.get_last_error())
    process = None
    try:
        process = subprocess.Popen(
            [
                GetModuleFileName(0),
                "-I",
                "-S",
                "-c",
                _LAUNCH,
                executable,
                *request.argv,
            ],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            cwd=request.cwd,
            env=request.env,
        )
        if not _assign(job, int(process._handle)):
            raise ctypes.WinError(ctypes.get_last_error())
        os.write(process.stdin.fileno(), b"1")
        return process, job
    except BaseException:
        if process is not None:
            _terminate(job, 1)
            process.kill()
            process.wait()
            for stream in (process.stdin, process.stdout, process.stderr):
                stream.close()
        _close(job)
        raise


def stop_job(job):
    if not _terminate(job, 1):
        raise ctypes.WinError(ctypes.get_last_error())


def close_job(job):
    _close(job)
