from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Book
from .serializers import BookSerializer, UserRegisterSerializer, UserLoginSerializer

# Token auth imports
from rest_framework.authtoken.models import Token
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated
from rest_framework.permissions import AllowAny


# Create your views here.
class BookListCreateAPIView(APIView):
    authentication_classes = [TokenAuthentication]  # Use TokenAuthentication for authentication
    permission_classes = [IsAuthenticated]  # Use IsAuthenticated for permission one the user that is logged in and authenticated can access the API

    def get(self, request):
        books=Book.objects.all()
        serializer=BookSerializer(books,many=True)
        return Response(serializer.data)

    def post(self, request):    
        serializer=BookSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    

class BookDetailAPIView(APIView):
     authentication_classes = [TokenAuthentication]  
     permission_classes = [IsAuthenticated] 

     def get_object(self, pk):
        try:
            return Book.objects.get(pk=pk)
        except Book.DoesNotExist:
            return None

     def get(self, request, pk):
         book=self.get_object(pk)
         if not book:
             return Response(status=status.HTTP_404_NOT_FOUND)
         serializer=BookSerializer(book)
         return Response(serializer.data)
     
     def put(self, request, pk):
         book=self.get_object(pk)
         if not book:
             return Response(status=status.HTTP_404_NOT_FOUND)
         serializer=BookSerializer(book,data=request.data)
         if serializer.is_valid():
             serializer.save()
             return Response(serializer.data)
         return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
     
     def patch(self, request, pk):
         book=self.get_object(pk)
         if not book:
             return Response(status=status.HTTP_404_NOT_FOUND)
         serializer=BookSerializer(book,data=request.data, partial=True)
         if serializer.is_valid():
             serializer.save()
             return Response(serializer.data)
         return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
     
     def delete(self, request, pk):
         book=self.get_object(pk)
         if not book:
             return Response(status=status.HTTP_404_NOT_FOUND)
         book.delete()
         return Response(status=status.HTTP_204_NO_CONTENT)
     
class RegisterAPIView(APIView):
    permission_classes = [AllowAny]  # overrides default


    def post(self, request):
        serializer=UserRegisterSerializer(data=request.data)
        if serializer.is_valid():
            user=serializer.save()
            token=Token.objects.create(user=user)
            return Response({'message': 'User created successfully!','token': token.key}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
         
class LoginAPIView(APIView):    
    def post(self, request):
        serializer = UserLoginSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.validated_data['user']
            token, _ = Token.objects.get_or_create(user=user)
            return Response({'token': token.key}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class LogoutAPIView(APIView):
    authentication_classes = [TokenAuthentication]  
    permission_classes = [IsAuthenticated] 

    def post(self, request):
        # Check if user is actually logged in
        if not request.user.is_authenticated:
            return Response({"message": "You are not logged in!"}, status=status.HTTP_401_UNAUTHORIZED)

        # Delete the token, logging out the user
        request.user.auth_token.delete()
        return Response({"message": "Logged out successfully!"}, status=status.HTTP_200_OK)
        
    