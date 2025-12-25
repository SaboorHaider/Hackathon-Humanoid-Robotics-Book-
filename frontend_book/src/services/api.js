// frontend_book/src/services/api.js

// Function to submit a query to the backend
export const submitQuery = async (queryData) => {
  // Create a timeout promise
  const timeoutPromise = new Promise((_, reject) => {
    setTimeout(() => {
      reject(new Error('Request timeout after 30 seconds'));
    }, 30000); // 30 second timeout as specified in our API contract
  });

  try {
    // Create the fetch promise - use environment variable or default to localhost
    const backendUrl = process.env.REACT_APP_BACKEND_URL || 'http://localhost:8000';
    const fetchPromise = fetch(`${backendUrl}/api/v1/ask`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(queryData),
    });

    // Race between fetch and timeout
    const response = await Promise.race([fetchPromise, timeoutPromise]);

    const data = await response.json();

    if (!response.ok) {
      // Handle error responses
      throw {
        status: response.status,
        message: data?.message || 'Server error occurred',
        error_code: data?.error_code || 'UNKNOWN_ERROR',
        details: data?.details || null
      };
    }

    return data;
  } catch (error) {
    // Handle different types of errors
    if (error.status) {
      // Server responded with error status
      throw error;
    } else if (error.message && error.message.includes('timeout')) {
      // Timeout error
      throw {
        status: 408,
        message: 'Request timeout after 30 seconds',
        error_code: 'REQUEST_TIMEOUT',
        details: error.message
      };
    } else if (error.name === 'TypeError' || (error.message && error.message.includes('fetch'))) {
      // Network error (e.g., server not available)
      throw {
        status: 0,
        message: 'No response received from server - please check if the backend is running',
        error_code: 'NETWORK_ERROR',
        details: error.message
      };
    } else {
      // Other errors
      throw {
        status: 0,
        message: error.message || 'Request setup error',
        error_code: 'REQUEST_ERROR',
        details: error
      };
    }
  }
};

// Function to get selected text from the page
export const getSelectedText = () => {
  return window.getSelection ? window.getSelection().toString().trim() : '';
};

// Function to get current page URL
export const getCurrentPageUrl = () => {
  return window.location.href;
};

// Function to validate query data before sending
export const validateQueryData = (queryData) => {
  const errors = [];

  if (!queryData.query || typeof queryData.query !== 'string' || queryData.query.trim().length === 0) {
    errors.push('Query is required and must be a non-empty string');
  }

  if (queryData.query && queryData.query.length > 1000) {
    errors.push('Query must be less than 1000 characters');
  }

  if (queryData.context && typeof queryData.context === 'string' && queryData.context.length > 5000) {
    errors.push('Context must be less than 5000 characters');
  }

  return {
    isValid: errors.length === 0,
    errors
  };
};