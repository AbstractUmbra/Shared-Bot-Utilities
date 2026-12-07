from __future__ import annotations

import datetime
from typing import TYPE_CHECKING, NamedTuple

if TYPE_CHECKING:
    import aiohttp

    from ._types.paste import CreateGistRequest, CreateGistResponse, GistExpiryShorthand, GistFileType, GistVisibility

URL_BASE: str = "https://paste.abstractumbra.dev"
API_BASE: str = f"{URL_BASE}/api"

__all__ = ("Gist", "OpenGistFile")


class OpenGistFile(NamedTuple):
    filename: str
    content: str


class Gist:
    def __init__(self, response: CreateGistResponse, /) -> None:
        self.id: str = response["id"]
        self.url: str = response["html_url"]
        self.expires: datetime.datetime | None = (
            datetime.datetime.fromisoformat(response["expires_at"]) if response["expires_at"] else None
        )

    async def delete(self, *, session: aiohttp.ClientSession, api_token: str) -> None:
        return await delete_gist(self.id, session=session, api_token=api_token)


async def create_gist(
    *,
    title: str | None = None,
    description: str | None = None,
    visibility: GistVisibility = "public",
    files: list[OpenGistFile],
    expiry: GistExpiryShorthand | datetime.datetime = "1hour",
    session: aiohttp.ClientSession,
    api_token: str,
) -> Gist:
    resolved_files: GistFileType = {"files": {}}
    for file in files:
        resolved_files[file.filename] = {"content": file.content}

    body: CreateGistRequest = {"files": resolved_files}

    if title:
        body["title"] = title
    if description:
        body["description"] = description
    if visibility:
        body["visibility"] = visibility

    if expiry:
        if isinstance(expiry, datetime.datetime):
            body["expires_at"] = expiry.replace(microsecond=0).isoformat()
        else:
            body["expire"] = expiry

    async with session.post(f"{API_BASE}/gists", headers={"Authorization": f"Bearer {api_token}"}, json=body) as resp:
        response: CreateGistResponse = await resp.json()
        print(response)

    return Gist(response)


async def delete_gist(gist_id: str, /, *, session: aiohttp.ClientSession, api_token: str) -> None:
    async with session.delete(f"{API_BASE}/gists/{gist_id}", headers={"Authorization": f"Bearer {api_token}"}) as resp:
        resp.raise_for_status()
