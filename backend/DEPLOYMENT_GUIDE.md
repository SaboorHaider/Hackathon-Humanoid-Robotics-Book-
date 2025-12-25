# Deployment Guide for Humanoid Robotics RAG Backend

## Deployment Options

This backend can be deployed to either Railway or Render. Both options are configured in this project.

## Option 1: Deploy to Railway

### Prerequisites
- Railway account (https://railway.app)
- Valid API keys for OpenAI, Qdrant, and Cohere

### Deployment Steps

1. **Sign up/Login to Railway**
   - Go to https://railway.app
   - Create an account or sign in

2. **Deploy from GitHub**
   - Click "New Project"
   - Select "Deploy from GitHub"
   - Choose your forked repository

3. **Configure Variables**
   - Set the following environment variables:
     ```
     OPENAI_API_KEY=your_openai_api_key
     QDRANT_API_KEY=your_qdrant_api_key
     QDRANT_URL=your_qdrant_url
     COHERE_API_KEY=your_cohere_api_key
     ```
   - These can be added in the "Variables" section of your Railway project

4. **Deploy**
   - Railway will automatically detect the `railway.json` configuration
   - The build and deployment will start automatically
   - Monitor the deployment logs in the "Logs" tab

5. **Verify Deployment**
   - Once deployed, access the health endpoint: `https://your-project-name.up.railway.app/health`
   - The API will be available at the provided URL

## Option 2: Deploy to Render

### Prerequisites
- Render account (https://render.com)
- Valid API keys for OpenAI, Qdrant, and Cohere

### Deployment Steps

1. **Sign up/Login to Render**
   - Go to https://render.com
   - Create an account or sign in

2. **Create Web Service**
   - Click "New +" and select "Web Service"
   - Connect to your GitHub repository

3. **Configure Build Settings**
   - Environment: Python
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `uvicorn main:app --host=0.0.0.0 --port=$PORT`
   - Health Check Path: `/health`

4. **Set Environment Variables**
   - Add the following environment variables:
     - `OPENAI_API_KEY`: Your OpenAI API key
     - `QDRANT_API_KEY`: Your Qdrant API key
     - `QDRANT_URL`: Your Qdrant URL
     - `COHERE_API_KEY`: Your Cohere API key

5. **Deploy**
   - Click "Create Web Service"
   - Render will automatically build and deploy your application
   - Monitor the deployment progress

6. **Verify Deployment**
   - Once deployed, access the health endpoint: `https://your-service.onrender.com/health`
   - The API will be available at the provided URL

## Environment Variables Required

All deployments require the following environment variables:

| Variable | Description | Example |
|----------|-------------|---------|
| `OPENAI_API_KEY` | API key for OpenAI services | `sk-...` |
| `QDRANT_API_KEY` | API key for Qdrant Cloud | `...` |
| `QDRANT_URL` | URL for Qdrant Cloud instance | `https://...cloud.qdrant.io:6333` |
| `COHERE_API_KEY` | API key for Cohere services | `...` |

## Docker Deployment

If you prefer to deploy using Docker:

```bash
# Build the image
docker build -t humanoid-robotics-rag .

# Run the container (with environment variables)
docker run -p 8000:8000 \
  -e OPENAI_API_KEY=your_key \
  -e QDRANT_API_KEY=your_key \
  -e QDRANT_URL=your_url \
  -e COHERE_API_KEY=your_key \
  humanoid-robotics-rag
```

## Health Checks

After deployment, verify the service is running:
- Health endpoint: `GET /health`
- Should return: `{"status": "healthy", "timestamp": "..."}`

## Troubleshooting

### Common Issues:
1. **500 Internal Server Error**: Check if all environment variables are set correctly
2. **API Key Errors**: Ensure API keys are valid and have proper permissions
3. **Qdrant Connection**: Verify Qdrant URL and API key are correct

### Logs:
- Check deployment logs in your platform dashboard
- Look for specific error messages related to missing API keys

## Scaling

Both platforms offer scaling options:
- Railway: Upgrade to Standard or Pro plans for more resources
- Render: Upgrade to Starter, Pro, or Premium plans for increased capacity