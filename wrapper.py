from functools import wraps
import logging

logger = logging.getLogger("access")

def log(view):
    @wraps(view)
    def log_call(request, *args, **kwargs):
        func_name = getattr(view, "__name__", view.__class__.__name__)
        user = getattr(request, "user", None)
        method = request.method
        path = request.get_full_path()

        match = getattr(request, "resolver_match", None)
        view_name = match.view_name if match else None

        ip_peer = request.META.get("REMOTE_ADDR")
        xff = request.META.get("HTTP_X_FORWARDED_FOR")
        ip = (xff.split(",")[0].strip() if xff else ip_peer)

        logs = {
            "Function": func_name,
            "ViewName": view_name,
            "User": str(user) if user else None,
            "UserId": getattr(user, "id", None) if user else None,
            "Method": method,
            "Path": path,
            "IP": ip,
        }

        logger.info("access=%s", logs)

        return view(request, *args, **kwargs)

    return log_call
