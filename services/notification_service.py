def send_notification(message):
    if not message:
        return {
            "status": "failed",
            "message": "Notification message required"
        }

    return {
        "status": "success",
        "message": message
    }