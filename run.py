
import asyncio
import uvicorn


if __name__ == "__main__":

    # Enable Windows subprocess-compatible event loop
    asyncio.set_event_loop_policy(
        asyncio.WindowsProactorEventLoopPolicy()
    )

    uvicorn.run(
        "app.main:app",
        host="127.0.0.1",
        port=4000,
        reload=False,
        loop="asyncio",
    )
