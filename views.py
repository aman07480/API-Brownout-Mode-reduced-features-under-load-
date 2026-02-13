from rest_framework.views import APIView
from rest_framework.response import Response

class ProductView(APIView):

    def get(self, request):
        data = {
            "id": 1,
            "name": "Laptop",
            "price": 50000,
        }

        # Heavy features
        if not request.brownout_mode:
            data["recommendations"] = ["Mouse", "Keyboard", "Bag"]
            data["analytics"] = {
                "views": 1200,
                "purchases": 300
            }

        return Response({
            "brownout": request.brownout_mode,
            "data": data
        })
