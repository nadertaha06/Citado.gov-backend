from fastapi import FastAPI


def create_app() -> FastAPI:
    app = FastAPI(
        title="Citado.gov API",
        version="0.1.0",
        description="Backend para monitoramento do Domicílio Judicial Eletrônico (DJE).",
    )

    @app.get("/healthz")
    async def healthz() -> dict[str, str]:
        return {"status": "ok"}

    return app


app = create_app()
