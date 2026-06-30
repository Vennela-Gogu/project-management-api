from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from sqlalchemy.exc import IntegrityError


def register_exception_handlers(app: FastAPI):

    @app.exception_handler(IntegrityError)
    async def integrity_error_handler(
        request: Request,
        exc: IntegrityError
    ):

        return JSONResponse(

            status_code=409,

            content={

                "error": "Email already in use."

            }

        )

    @app.exception_handler(Exception)
    async def global_exception_handler(
        request: Request,
        exc: Exception
    ):

        return JSONResponse(

            status_code=500,

            content={

                "error": "Internal server error."

            }

        )