from ninja import NinjaAPI

api = NinjaAPI(
    title="MapsRouters API",
    version="1.0.0",
    description="API construída com Django Ninja",
)


@api.get("/health", tags=["System"])
def health_check(request):
    return {"status": "ok"}
