"""Update only the existing front-matter revision date of a statistics page."""
import re
from datetime import date, datetime, timedelta, timezone

JST = timezone(timedelta(hours=9))


def mark_updated(content, day=None):
    """Use the actual candidate revision day in JST, not the data period."""
    day = datetime.now(JST).date() if day is None else day
    if not content.startswith("---\n"):
        raise ValueError("Missing statistics front matter")
    end = content.find("\n---\n", 4)
    if end == -1:
        raise ValueError("Missing statistics front matter terminator")
    header = content[:end]
    matches = list(re.finditer(r"(?m)^last_modified_at: (\d{4}-\d{2}-\d{2})$", header))
    if len(matches) != 1 or len(re.findall(r"(?m)^last_modified_at\s*:", header)) != 1:
        raise ValueError("Expected exactly one last_modified_at property")
    match = matches[0]
    if day < date.fromisoformat(match.group(1)):
        raise ValueError("Statistics revision date would regress")
    return content[:match.start(1)] + day.isoformat() + content[match.end(1):]
