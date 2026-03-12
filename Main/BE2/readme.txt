this backend provides a single prediction endpoint that accepts an image and returns breed classification data.

1. API Endpoint Details
{
    URL: http://127.0.0.1:5000/predict (for local testing). If deployed, this URL will change to the public server address.
    Method: POST
}

2. Request Body (Input) The frontend must send the image file in the body of the POST request.
{
    Content-Type: multipart/form-data

    Key Name: The image file must be sent with the key name file.

    Example Input: The frontend will send a form that contains a file attached to the file key.
}



3. Response Body (Output) The API will return a JSON object with a status code.
{
    Success Response (Status Code: 200 OK)
        The API returns a JSON object containing a list of predictions.

        Each prediction includes the detected breed and the confidence score.

        If no animal is detected, the predictions array will be empty.

        Example: JSON
            {
            "predictions": [
                {
                "breed": "Gir",
                "confidence": 0.95
                }
            ]
            }
    
    Error Response (Status Code: 400 Bad Request or 500 Internal Server Error)
        In case of an error (e.g., no file provided, bad file format, or a server issue), the API will return a JSON object with a key named "error".

        Example:JSON
            {
            "error": "No image file provided"
            }
}