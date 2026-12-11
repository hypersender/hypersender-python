# Changelog

All notable changes to `hypersender` will be documented in this file.

## Unreleased

- `otp.request_code` now always sends `use_number`, `use_letter` and `all_capital`, defaulting to True, False and False. The API rejects the request with a 422 error without them. `name` is also required by the API.
- `otp.generate_link` now sends `expires` (1800) and fills any message key you leave out (prompt, success, failed, expired) with a default text, for the same reason. `name` and both callback URLs are required by the API.

## 1.0.1

- List the supported Python versions (3.10-3.14) in the package metadata.

## 1.0.0

- First release: WhatsApp, WhatsApp contacts, SMS, OTP, and Enterprise instance management, covering every endpoint of the Hypersender v2 API.
