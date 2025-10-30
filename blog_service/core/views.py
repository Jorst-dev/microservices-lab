from django.http import JsonResponse
from django.db import connections
import redis, os

def healthz(request):
    # DB
    db_ok = False
    try:
        c = connections['default']
        c.cursor().execute('SELECT 1;')
        db_ok = True
    except Exception as e:
        db_ok = False
    # Redis
    redis_ok = False
    try:
        r = redis.Redis(host=os.getenv('REDIS_HOST','redis'), port=int(os.getenv('REDIS_PORT',6379)), socket_connect_timeout=1)
        r.ping()
        redis_ok = True
    except Exception:
        redis_ok = False
    status = 200 if db_ok and redis_ok else 503
    return JsonResponse({'db': db_ok, 'redis': redis_ok}, status=status)
