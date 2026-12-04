"""Upload cropped question/context images to Supabase Storage via the
signed-upload-URL flow (a direct PUT to the object endpoint fails
unreliably with an RLS error even with a correct policy -- this two-step
flow is the documented workaround).

Usage:
    from supabase_upload import upload_image

    ok, detail = upload_image(SUPABASE_URL, SUPABASE_SECRET_KEY,
                               "practice-question-images", "images/foo.png")
    if not ok:
        print("upload failed:", detail)

Gotcha this module exists to avoid repeating: the sign endpoint's JSON
response has a `url` field that is a RELATIVE path already rooted at
`/object/...` (e.g. "/object/upload/sign/<bucket>/<file>?token=..."), NOT
at `/storage/v1/object/...`. Naively concatenating SUPABASE_URL + that path
gives a URL missing the `/storage/v1` prefix and the PUT 404s with
"requested path is invalid". The upload URL must be built as
SUPABASE_URL + "/storage/v1" + url.
"""

import os
import requests


CONTENT_TYPES = {".png": "image/png", ".webp": "image/webp",
                 ".jpg": "image/jpeg", ".jpeg": "image/jpeg"}


def content_type_for(path):
    """Content-Type from the file extension; image/png for anything unknown
    (the old fixed value, so existing .png callers behave exactly as before)."""
    return CONTENT_TYPES.get(os.path.splitext(path)[1].lower(), "image/png")


def upload_image(supabase_url, anon_key, bucket, local_path, remote_filename=None, content_type=None):
    """Upload a single local image file to a Supabase Storage bucket.
    content_type defaults to the type that follows from the extension
    (.png -> image/png, .webp -> image/webp; kaartenkatern maps are WebP).
    Returns (True, None) on success (HTTP 200 from the PUT), or
    (False, "sign"/"put", status_code, response_text) on failure.
    """
    remote_filename = remote_filename or os.path.basename(local_path)
    # Only the apikey header: an sb_secret_ key is not a JWT and is
    # rejected when sent as "Authorization: Bearer".
    headers = {
        "apikey": anon_key,
        "Content-Type": "application/json",
    }
    sign_url = f"{supabase_url}/storage/v1/object/upload/sign/{bucket}/{remote_filename}"
    r = requests.post(sign_url, headers=headers, json={}, timeout=30)
    if r.status_code != 200:
        return False, ("sign", r.status_code, r.text[:300])

    upload_url = r.json().get("url")
    if not upload_url:
        return False, ("sign", r.status_code, f"no url in response: {r.text[:300]}")
    if upload_url.startswith("/"):
        upload_url = supabase_url + "/storage/v1" + upload_url

    with open(local_path, "rb") as f:
        img_bytes = f.read()
    put_headers = {
        "apikey": anon_key,
        "Content-Type": content_type or content_type_for(remote_filename),
    }
    r2 = requests.put(upload_url, headers=put_headers, data=img_bytes, timeout=60)
    if r2.status_code != 200:
        return False, ("put", r2.status_code, r2.text[:300])
    return True, None


def upload_all(supabase_url, anon_key, bucket, image_dir):
    """Upload every file in image_dir. Returns (successes, failures) where
    failures is a list of (filename, stage, status_code, detail).
    """
    successes, failures = [], []
    for fname in sorted(os.listdir(image_dir)):
        ok, detail = upload_image(supabase_url, anon_key, bucket, os.path.join(image_dir, fname), fname)
        if ok:
            successes.append(fname)
        else:
            failures.append((fname, *detail))
    return successes, failures
