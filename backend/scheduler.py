"""
scheduler.py - Cross-platform background reminder & Windows buzzer alarm scheduler
"""

from __future__ import annotations

import subprocess
import sys
import threading
import time
from datetime import date, datetime, timedelta
from typing import Optional

if sys.platform == "win32":
    import winsound
else:
    winsound = None

_scheduler_thread: Optional[threading.Thread] = None
_stop_event = threading.Event()

_today_notification_sent: bool = False
_today_alarm_sent: bool = False
_last_check_date: Optional[date] = None


def send_notification(title: str, message: str) -> None:
    """Send a native Windows 10/11 Toast notification; no-op on Linux cloud servers."""
    if sys.platform != "win32":
        print(f"[Scheduler] Cloud/non-Windows notification log: {title} - {message}")
        return

    safe_title = title.replace("'", "''")
    safe_msg = message.replace("'", "''")
    ps_script = (
        "[Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] > $null;"
        "[Windows.Data.Xml.Dom.XmlDocument, Windows.Data.Xml.Dom.XmlDocument, ContentType = WindowsRuntime] > $null;"
        "$xml = New-Object Windows.Data.Xml.Dom.XmlDocument;"
        f"$xml.LoadXml('<toast><visual><binding template=\"ToastText02\"><text id=\"1\">{safe_title}</text><text id=\"2\">{safe_msg}</text></binding></visual></toast>');"
        "$toast = [Windows.UI.Notifications.ToastNotification]::new($xml);"
        "[Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier('PrepMaster').Show($toast)"
    )
    try:
        subprocess.Popen(
            ["powershell", "-NoProfile", "-WindowStyle", "Hidden", "-Command", ps_script],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        print(f"[Scheduler] Notification triggered: {title}")
    except Exception as exc:
        print(f"[Scheduler] Notification fallback ({title}): {exc}")


def play_alarm_sound() -> None:
    """Play a buzzer alarm using Windows built-in winsound.Beep when on Windows."""
    if winsound is None:
        print("[Scheduler] Hardware buzzer skipped on non-Windows host (browser AudioContext buzzer remains active).")
        return
    try:
        patterns = [
            (880, 260),
            (988, 260),
            (1047, 420),
        ]
        for _ in range(3):
            for freq, duration in patterns:
                winsound.Beep(freq, duration)
                time.sleep(0.05)
            time.sleep(0.35)
        print("[Scheduler] Buzzer alarm played.")
    except Exception as exc:
        print(f"[Scheduler] Could not play winsound alarm: {exc}")


def _load_settings() -> dict:
    try:
        from database import SessionLocal, Settings
        db = SessionLocal()
        try:
            s = db.query(Settings).filter(Settings.id == 1).first()
            if s:
                return {
                    "reminder_time": s.reminder_time or "09:00",
                    "alarm_enabled": bool(s.alarm_enabled),
                    "sound_enabled": bool(s.sound_enabled),
                    "daily_goal": int(s.daily_goal or 15),
                }
        finally:
            db.close()
    except Exception as exc:
        print(f"[Scheduler] Settings read error: {exc}")
    return {
        "reminder_time": "09:00",
        "alarm_enabled": True,
        "sound_enabled": True,
        "daily_goal": 15,
    }


def _get_today_progress() -> tuple[bool, int]:
    try:
        from database import SessionLocal, DailySession
        db = SessionLocal()
        try:
            session = db.query(DailySession).filter(DailySession.date == date.today()).first()
            if not session:
                return False, 0
            return bool(session.is_complete), len(session.questions_completed_list)
        finally:
            db.close()
    except Exception as exc:
        print(f"[Scheduler] Session read error: {exc}")
        return False, 0


def get_reminder_status() -> dict:
    """Compute live reminder & buzzer state for the frontend AlarmBanner."""
    settings = _load_settings()
    reminder_str = settings["reminder_time"]
    try:
        h, m = map(int, reminder_str.split(":"))
    except ValueError:
        h, m = 9, 0

    now = datetime.now()
    reminder_dt = now.replace(hour=h, minute=m, second=0, microsecond=0)
    alarm_dt = reminder_dt + timedelta(hours=1)
    today_complete, completed_cnt = _get_today_progress()

    should_notify = (not today_complete) and now >= reminder_dt
    should_ring = (
        settings["alarm_enabled"]
        and settings["sound_enabled"]
        and (not today_complete)
        and now >= alarm_dt
    )
    return {
        "should_notify": should_notify,
        "should_ring_alarm": should_ring,
        "reminder_time": reminder_str,
        "alarm_enabled": settings["alarm_enabled"],
        "sound_enabled": settings["sound_enabled"],
        "today_complete": today_complete,
        "completed": completed_cnt,
        "daily_goal": settings["daily_goal"],
    }


def trigger_test_alarm() -> None:
    """Trigger immediate notification + buzzer sound in background thread."""
    def _run():
        send_notification(
            title="PrepMaster Buzzer Test",
            message="Your daily reminder and buzzer alarm are working! Keep your streak alive!",
        )
        play_alarm_sound()

    threading.Thread(target=_run, daemon=True).start()


def check_and_remind() -> None:
    global _today_notification_sent, _today_alarm_sent, _last_check_date

    today = date.today()
    now = datetime.now()

    if _last_check_date != today:
        _today_notification_sent = False
        _today_alarm_sent = False
        _last_check_date = today

    status = get_reminder_status()
    if status["today_complete"]:
        _today_notification_sent = True
        return

    reminder_str = status["reminder_time"]
    try:
        h, m = map(int, reminder_str.split(":"))
    except ValueError:
        h, m = 9, 0

    reminder_dt = now.replace(hour=h, minute=m, second=0, microsecond=0)
    alarm_dt = reminder_dt + timedelta(hours=1)

    if not _today_notification_sent and reminder_dt <= now < alarm_dt:
        send_notification(
            title="PrepMaster Daily Reminder",
            message=f"You solved {status['completed']}/{status['daily_goal']} questions today. Open PrepMaster to keep your streak!",
        )
        _today_notification_sent = True

    if (
        status["alarm_enabled"]
        and status["sound_enabled"]
        and not _today_alarm_sent
        and now >= alarm_dt
    ):
        send_notification(
            title="PrepMaster Streak Alarm!",
            message="Daily goal incomplete! Complete your 15 placement questions now.",
        )
        play_alarm_sound()
        _today_alarm_sent = True


def _scheduler_loop() -> None:
    print("[Scheduler] Background reminder thread started.")
    while not _stop_event.is_set():
        try:
            check_and_remind()
        except Exception as exc:
            print(f"[Scheduler] Loop error: {exc}")
        _stop_event.wait(timeout=60)


def start_scheduler() -> None:
    global _scheduler_thread
    if _scheduler_thread is not None and _scheduler_thread.is_alive():
        return
    _stop_event.clear()
    _scheduler_thread = threading.Thread(target=_scheduler_loop, name="PrepMasterScheduler", daemon=True)
    _scheduler_thread.start()


def stop_scheduler() -> None:
    global _scheduler_thread
    _stop_event.set()
    if _scheduler_thread and _scheduler_thread.is_alive():
        _scheduler_thread.join(timeout=3)
    _scheduler_thread = None


if __name__ == "__main__":
    print("[Scheduler] Running standalone reminder monitor. Press Ctrl+C to exit.")
    start_scheduler()
    try:
        while True:
            time.sleep(60)
    except KeyboardInterrupt:
        stop_scheduler()
