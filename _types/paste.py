from typing import Literal, Required, TypedDict

type GistVisibility = Literal["public", "unlisted", "private"]
type GistExpiryShorthand = Literal["never", "1hour", "12hours", "1day", "7days", "15days"]
type GistFileType = dict[str, dict[Literal["content"], str]]


class CreateGistRequest(TypedDict, total=False):
    title: str
    description: str
    visibility: GistVisibility
    expire: GistExpiryShorthand
    expires_at: str
    # {"files": {"<filename": {"content": "abcd"}}}  # ruff: ignore[commented-out-code]
    files: Required[GistFileType]


class _GistOwner(TypedDict):
    id: int
    login: str
    username: str
    avatar_url: str
    type: str
    created_at: str


class _GistFile(TypedDict):
    filename: str
    type: str
    language: str
    size: int
    truncated: bool
    content: str
    encoding: str


class _CommitAuthor(TypedDict):
    name: str
    email: str


class _GistChange(TypedDict):
    files_changed: int
    additions: int
    deletions: int
    total: int


class _GistCommit(TypedDict):
    version: str
    author: _CommitAuthor
    user: _GistOwner
    change_status: _GistChange
    committed_at: str


class Gist(TypedDict):
    id: str
    slug_url: str
    owner: _GistOwner
    title: str
    html_url: str
    description: str
    public: bool
    visibility: GistVisibility
    like_count: int
    fork_count: int
    comment_count: int
    clone_url: str
    ssh_url: str
    topics: list[str]
    archived: bool
    created_at: str
    updated_at: str
    expires_at: str


class CreateGistResponse(Gist):
    fork_of: Gist
    forks: list[Gist]
    files: dict[str, _GistFile]
    commits: list[_GistCommit]
    truncated: bool
