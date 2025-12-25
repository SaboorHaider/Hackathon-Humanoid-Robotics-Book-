# Frontend Configuration Guide

## API Integration

The frontend RAG chatbot is configured to connect to the backend API using environment variables.

### Environment Variables

The frontend uses the following environment variable:

- `REACT_APP_BACKEND_URL`: The base URL of your deployed backend API

### Configuration Steps

1. **After deploying your backend**, update the `.env` file in the `frontend_book` directory:
   ```env
   REACT_APP_BACKEND_URL=https://your-deployed-backend-url
   ```

2. **For Railway deployment**, the URL format is:
   ```
   REACT_APP_BACKEND_URL=https://your-project-name.up.railway.app
   ```

3. **For Render deployment**, the URL format is:
   ```
   REACT_APP_BACKEND_URL=https://your-service.onrender.com
   ```

### API Endpoints Used

The frontend makes requests to the following backend endpoints:
- `POST /api/v1/ask` - Main endpoint for asking questions to the RAG agent
- `GET /health` - Health check endpoint (for testing)

### Development vs Production

- **Development**: Set `REACT_APP_BACKEND_URL=http://localhost:8000` to connect to local backend
- **Production**: Set to your deployed backend URL

### Testing the Connection

After updating the backend URL:
1. Restart the frontend application
2. Open the chatbot and try asking a question
3. Check browser console for any network errors
4. Verify that the backend health endpoint is accessible

### Troubleshooting

**Common Issues:**
- CORS errors: Ensure your backend allows requests from your frontend origin
- Network errors: Verify the backend URL is correct and accessible
- Timeout errors: Check if the backend is responding within 30 seconds

**Verification Steps:**
1. Test the health endpoint: `curl https://your-backend-url/health`
2. Check browser network tab for API request details
3. Verify environment variable is loaded: `console.log(process.env.REACT_APP_BACKEND_URL)` in your code