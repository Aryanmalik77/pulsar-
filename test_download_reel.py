"""
Pulsar System – Instagram Reel Download Pipeline
==================================================
Pipeline:
  1. Try yt-dlp direct download (no auth)
  2. If blocked → Playwright programmatic login (fast, reliable)
  3. Export session cookies → Retry yt-dlp with cookies
  4. If Playwright login hits captcha → escalate to UIAgent visual fallback
"""

import os
import sys
import asyncio
import time
import json

# ── Environment ──────────────────────────────────────────────────────
os.environ["GEMINI_API_KEY"] = "AIzaSyCIowcDdDNFOrsfnFP442KSYKJWal3iJb0"

ROOT = r"C:\Users\HP\Pulsar"
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

GRAVITY_PATH = os.path.join(ROOT, "GravityDownPy")
if GRAVITY_PATH not in sys.path:
    sys.path.insert(0, GRAVITY_PATH)

TARGET_URL = "https://www.instagram.com/aryan_malik_077/reel/DTF_Zx7kuENcw3_BpPWwURtJzHXEf12llUPysc0/?hl=en"
OUTPUT_DIR = os.path.join(ROOT, "downloads")
DOMAIN = "instagram.com"
COOKIE_FILE = os.path.join(ROOT, f"{DOMAIN}_cookies.txt")

IG_USERNAME = "aryan_malik_077"
IG_PASSWORD = "Ar@151203"


# ─────────────────────────────────────────────────────────────────────
# STEP 1: Try yt-dlp direct download
# ─────────────────────────────────────────────────────────────────────
def try_ytdlp_download(url: str, cookie_file: str = None) -> dict:
    import yt_dlp

    ydl_opts = {
        "quiet": False,
        "no_warnings": False,
        "format": "best",
        "outtmpl": os.path.join(OUTPUT_DIR, "%(title)s.%(ext)s"),
    }
    if cookie_file and os.path.exists(cookie_file):
        ydl_opts["cookiefile"] = cookie_file
        print(f"[yt-dlp] Using cookie file: {cookie_file}")

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"\n{'='*60}")
            print(f"[yt-dlp] Attempting: {url}")
            print(f"{'='*60}")
            info = ydl.extract_info(url, download=True)
            title = info.get("title", "unknown")
            ext = info.get("ext", "mp4")
            print(f"\n[SUCCESS] Downloaded: {title}.{ext}")
            return {"status": "success", "title": title, "ext": ext}
    except Exception as e:
        error_msg = str(e).lower()
        print(f"\n[yt-dlp ERROR] {e}")
        auth_keywords = ["login", "sign in", "private", "not available",
                         "403", "restricted", "authenticate", "unauthorized"]
        needs_auth = any(kw in error_msg for kw in auth_keywords)
        return {"status": "auth_required" if needs_auth else "failed",
                "error": str(e), "needs_auth": needs_auth}


# ─────────────────────────────────────────────────────────────────────
# STEP 2: Playwright programmatic login (fast & reliable)
# ─────────────────────────────────────────────────────────────────────
async def playwright_login(username: str, password: str) -> bool:
    """
    Uses Playwright to log into Instagram via direct DOM interaction.
    Exports cookies in Netscape format for yt-dlp consumption.
    Returns True if sessionid cookie was captured.
    """
    from playwright.async_api import async_playwright

    print(f"\n{'='*60}")
    print(f"[STEP 2] Playwright Programmatic Login")
    print(f"{'='*60}")

    async with async_playwright() as p:
        browser = await p.chromium.launch(
            headless=False,
            args=["--window-position=0,0", "--window-size=1280,720"]
        )
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
            viewport={"width": 1280, "height": 720},
        )
        page = await context.new_page()

        try:
            print("[Playwright] Navigating to Instagram login...")
            await page.goto("https://www.instagram.com/accounts/login/", wait_until="domcontentloaded", timeout=30000)
            # Give JS time to hydrate — Instagram is an SPA
            await page.wait_for_timeout(5000)

            # Dismiss cookie/consent banners (Instagram uses various text)
            for btn_text in ["Allow essential and optional cookies", "Allow all cookies",
                             "Only allow essential cookies", "Accept", "Allow"]:
                try:
                    btn = page.locator(f'button:has-text("{btn_text}")')
                    if await btn.count() > 0:
                        await btn.first.click(timeout=3000)
                        print(f"[Playwright] Dismissed consent banner: '{btn_text}'")
                        await page.wait_for_timeout(2000)
                        break
                except Exception:
                    continue

            # Wait for login form to appear (try multiple selectors)
            print("[Playwright] Waiting for login form...")
            username_input = None
            for selector in ['input[name="username"]', 'input[aria-label="Phone number, username, or email"]',
                             'input[type="text"]']:
                try:
                    locator = page.locator(selector).first
                    await locator.wait_for(state="visible", timeout=15000)
                    username_input = locator
                    print(f"[Playwright] Found username input via: {selector}")
                    break
                except Exception:
                    continue

            if not username_input:
                print("[Playwright] ❌ Could not find username input field!")
                # Take a diagnostic screenshot
                await page.screenshot(path=os.path.join(OUTPUT_DIR, "login_debug.png"))
                print(f"[Playwright] Screenshot saved to {OUTPUT_DIR}/login_debug.png")
                await browser.close()
                return False

            # Fill username
            print(f"[Playwright] Filling username: {username}")
            await username_input.click()
            await page.wait_for_timeout(300)
            await username_input.fill(username)
            await page.wait_for_timeout(500)

            # Fill password
            print("[Playwright] Filling password...")
            password_input = None
            for selector in ['input[name="password"]', 'input[aria-label="Password"]',
                             'input[type="password"]']:
                try:
                    locator = page.locator(selector).first
                    if await locator.is_visible():
                        password_input = locator
                        break
                except Exception:
                    continue
            
            if not password_input:
                print("[Playwright] ❌ Could not find password input!")
                await browser.close()
                return False

            await password_input.click()
            await page.wait_for_timeout(300)
            await password_input.fill(password)
            await page.wait_for_timeout(500)

            # Click Log In button
            print("[Playwright] Clicking Log In...")
            login_btn = None
            for selector in ['button[type="submit"]', 'button:has-text("Log in")',
                             'button:has-text("Log In")', 'div[role="button"]:has-text("Log in")']:
                try:
                    locator = page.locator(selector).first
                    if await locator.is_visible():
                        login_btn = locator
                        break
                except Exception:
                    continue

            if login_btn:
                await login_btn.click()
            else:
                # Fallback: press Enter
                print("[Playwright] No login button found, pressing Enter...")
                await password_input.press("Enter")

            # Wait for navigation / session cookie
            print("[Playwright] Waiting for authentication...")
            captcha_detected = False
            session_acquired = False

            for attempt in range(30):  # 60 seconds max
                await page.wait_for_timeout(2000)
                cookies = await context.cookies()
                
                # Check for sessionid (Instagram's auth cookie)
                if any(c["name"] == "sessionid" for c in cookies):
                    print(f"[Playwright] ✅ sessionid cookie captured!")
                    session_acquired = True
                    break

                # Check for "Save Login Info" dialog (means login succeeded!)
                try:
                    save_btn = page.locator('button:has-text("Not Now"), button:has-text("Save Info"), button:has-text("Not now")')
                    if await save_btn.count() > 0:
                        await save_btn.first.click(timeout=3000)
                        print("[Playwright] Dismissed 'Save Login Info' dialog")
                        await page.wait_for_timeout(2000)
                        cookies = await context.cookies()
                        if any(c["name"] == "sessionid" for c in cookies):
                            session_acquired = True
                            print(f"[Playwright] ✅ sessionid captured after dialog!")
                            break
                except Exception:
                    pass

                # Check for "Turn on Notifications" dialog
                try:
                    notif_btn = page.locator('button:has-text("Not Now")')
                    if await notif_btn.count() > 0:
                        await notif_btn.first.click(timeout=2000)
                        print("[Playwright] Dismissed notifications dialog")
                except Exception:
                    pass

                # Check for error messages
                try:
                    error_el = page.locator('#slfErrorAlert, [role="alert"]')
                    if await error_el.count() > 0:
                        error_text = await error_el.first.text_content()
                        if error_text and len(error_text.strip()) > 0:
                            print(f"[Playwright] ⚠️ Login error: {error_text.strip()}")
                            break
                except Exception:
                    pass

                # Check for captcha / challenge
                current_url = page.url
                if "challenge" in current_url or "captcha" in current_url:
                    print(f"[Playwright] ⚠️ Challenge/Captcha at: {current_url}")
                    captcha_detected = True
                    break
                
                if attempt % 5 == 0:
                    print(f"[Playwright] Waiting... ({attempt+1}/30, url: {current_url[:80]})")

            if session_acquired:
                cookies = await context.cookies()
                _export_cookies_netscape(cookies, COOKIE_FILE)
                print(f"[Playwright] Cookies exported to {COOKIE_FILE}")
                await browser.close()
                return True

            if captcha_detected:
                print("[Playwright] Captcha detected — escalating to UIAgent visual fallback...")
                success = await _escalate_to_ui_agent(context, page)
                if success:
                    cookies = await context.cookies()
                    _export_cookies_netscape(cookies, COOKIE_FILE)
                    print(f"[UIAgent] Cookies exported to {COOKIE_FILE}")
                await browser.close()
                return success

            # Final check — maybe we're logged in but sessionid wasn't detected
            cookies = await context.cookies()
            if any(c["name"] in ("sessionid", "ds_user_id") for c in cookies):
                _export_cookies_netscape(cookies, COOKIE_FILE)
                print(f"[Playwright] ✅ Session detected via ds_user_id!")
                await browser.close()
                return True

            print("[Playwright] ❌ Login timed out without session.")
            await page.screenshot(path=os.path.join(OUTPUT_DIR, "login_timeout_debug.png"))
            await browser.close()
            return False

        except Exception as e:
            import traceback
            traceback.print_exc()
            print(f"[Playwright] Fatal error: {e}")
            try:
                await browser.close()
            except Exception:
                pass
            return False


def _export_cookies_netscape(cookies: list, output_path: str):
    """Convert Playwright cookies to Netscape format for yt-dlp."""
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("# Netscape HTTP Cookie File\n")
        f.write("# Generated by Pulsar System via Playwright\n\n")
        for c in cookies:
            domain_val = c.get("domain", "")
            include_sub = "TRUE" if domain_val.startswith(".") else "FALSE"
            path = c.get("path", "/")
            secure = "TRUE" if c.get("secure", False) else "FALSE"
            expires = int(c.get("expires", 0))
            if expires <= 0:
                expires = int(time.time()) + 86400 * 30  # 30 days
            name = c.get("name", "")
            value = c.get("value", "")
            f.write(f"{domain_val}\t{include_sub}\t{path}\t{secure}\t{expires}\t{name}\t{value}\n")


async def _escalate_to_ui_agent(context, page) -> bool:
    """
    When Playwright hits a captcha, hand off to UIAgent for visual solving.
    The browser is ALREADY OPEN — UIAgent just needs to observe and interact.
    """
    print(f"\n{'='*60}")
    print(f"[STEP 2b] UIAgent Captcha/Challenge Solver")
    print(f"{'='*60}")

    try:
        from pulsar_swarm.ui_interaction.core.ui_agent import UIAgent
        ui = UIAgent()
        instruction = (
            "There is a Chromium browser window open on an Instagram challenge/captcha page. "
            "Solve the captcha or complete the security challenge to proceed with login. "
            "Do NOT close the browser window."
        )
        await ui.run_agentic(instruction)

        # Check if session was acquired after UIAgent work
        cookies = await context.cookies()
        return any(c["name"] == "sessionid" for c in cookies)
    except Exception as e:
        print(f"[UIAgent] Escalation failed: {e}")
        return False


# ─────────────────────────────────────────────────────────────────────
# MAIN PIPELINE
# ─────────────────────────────────────────────────────────────────────
async def async_main():
    print(r"""
    ╔═══════════════════════════════════════════════════════════╗
    ║    PULSAR SYSTEM — Instagram Reel Download Pipeline      ║
    ║    yt-dlp → Playwright Login → Retry                     ║
    ╚═══════════════════════════════════════════════════════════╝
    """)
    print(f"Target: {TARGET_URL}")
    print(f"Output: {OUTPUT_DIR}")
    print()

    # ── Phase 1: Direct download attempt ──
    result = try_ytdlp_download(TARGET_URL)

    if result["status"] == "success":
        print(f"\n✅ Download complete on first attempt!")
        return

    # ── Phase 2: Playwright login ──
    print(f"\n⚠️  Download blocked: {result.get('error', 'Unknown')[:100]}")
    print(f"    Triggering Playwright login fallback...")

    auth_success = await playwright_login(IG_USERNAME, IG_PASSWORD)

    if auth_success:
        # ── Phase 3: Retry with cookies ──
        print(f"\n{'='*60}")
        print(f"[STEP 3] Retrying download with authenticated cookies")
        print(f"{'='*60}")
        retry_result = try_ytdlp_download(TARGET_URL, cookie_file=COOKIE_FILE)
        if retry_result["status"] == "success":
            print(f"\n✅ Download succeeded after login!")
        else:
            print(f"\n❌ Download still failed: {retry_result.get('error', 'Unknown')[:120]}")
    else:
        print(f"\n❌ Login failed. Cannot proceed.")


if __name__ == "__main__":
    asyncio.run(async_main())
