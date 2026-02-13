from .utils import is_high_load

class BrownoutMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.brownout_mode = is_high_load()
        response = self.get_response(request)
        return response
