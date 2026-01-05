#!/usr/bin/env python
"""Script para iniciar o servidor"""
import sys
sys.dont_write_bytecode = True

if __name__ == "__main__":
    import uvicorn
    
    # Forçar reimportação
    if 'app.schema' in sys.modules:
        del sys.modules['app.schema']
    if 'app.main' in sys.modules:
        del sys.modules['app.main']
    
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=False,
    )

