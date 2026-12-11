from __future__ import annotations

from typing import Any

from ._base import Service

# The API rejects /generate-link (422) unless the expiry and all four messages are sent.
DEFAULT_LINK_EXPIRES = 1800
DEFAULT_LINK_MESSAGE = {
    "prompt": "Send me my login link",
    "success": "Here is your link: {link}",
    "failed": "Login failed, please try again later.",
    "expired": "This link has expired. Please request another one.",
}


class OTP(Service):
    """One-time passwords over WhatsApp or SMS: `hs.otp`."""

    def request_code(
        self,
        chat_id: str,
        *,
        length: int | None = None,
        use_number: bool = True,
        use_letter: bool = False,
        all_capital: bool = False,
        name: str | None = None,
        expires: int | None = None,
    ) -> Any:
        """Send a one-time code. `length` is 4-10; `expires` is seconds (60-1800);
        `name` is your app or company name shown in the message, and the API requires it.
        `use_number`, `use_letter` and `all_capital` are always sent, because the API
        rejects the request without them."""
        return self._request(
            "POST",
            "/request-code",
            json={
                "chatId": chat_id,
                "length": length,
                "useNumber": use_number,
                "useLetter": use_letter,
                "allCapital": all_capital,
                "name": name,
                "expires": expires,
            },
        )

    def validate_code(self, chat_id: str, code: str) -> Any:
        """Check a code the user entered."""
        return self._request("POST", "/validate-code", json={"chatId": chat_id, "code": code})

    def generate_link(
        self,
        chat_id: str,
        *,
        expires: int | None = None,
        name: str | None = None,
        message: dict[str, str] | None = None,
        callback: dict[str, str] | None = None,
    ) -> Any:
        """Create a WhatsApp OTP link the user opens to verify.
        `name` and both `callback` URLs (keys: success, failed) are required by the API.
        `message` keys: prompt, success, failed, expired; any you leave out use a default.
        `expires` defaults to 1800 seconds."""
        return self._request(
            "POST",
            "/generate-link",
            json={
                "chatId": chat_id,
                "expires": DEFAULT_LINK_EXPIRES if expires is None else expires,
                "name": name,
                "message": {**DEFAULT_LINK_MESSAGE, **(message or {})},
                "callback": callback,
            },
        )
