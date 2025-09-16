const express = require('express');
const cors = require('cors');
const swaggerUi = require('swagger-ui-express');
const swaggerJsdoc = require('swagger-jsdoc');
const { initializeDatabase, seedDatabase } = require('./src/database');
const mappingRoutes = require('./src/routes/mappings');

const app = express();
const PORT = process.env.PORT || 8000;

// Middleware
app.use(cors());
app.use(express.json());

// Swagger configuration
const swaggerOptions = {
  definition: {
    openapi: '3.0.0',
    info: {
      title: 'AYUSH-ICD11 Integration API',
      version: '1.0.0',
      description: 'API for integrating AYUSH terminologies with ICD-11 via TM2 for EMR systems',
    },
    servers: [
      {
        url: `http://localhost:${PORT}`,
        description: 'Development server',
      },
    ],
  },
  apis: ['./src/routes/*.js'],
};

const specs = swaggerJsdoc(swaggerOptions);
app.use('/docs', swaggerUi.serve, swaggerUi.setup(specs));

// Health check endpoint
app.get('/health', (req, res) => {
  res.json({
    status: 'success',
    message: 'AYUSH-ICD11 Integration API is running',
    timestamp: new Date().toISOString()
  });
});

// Root endpoint
app.get('/', (req, res) => {
  res.json({
    status: 'success',
    message: 'AYUSH-ICD11 Integration API is running',
    version: '1.0.0',
    endpoints: {
      health: '/health',
      docs: '/docs',
      api: '/api/v1'
    }
  });
});

// API routes
app.use('/api/v1', mappingRoutes);

// Error handling middleware
app.use((err, req, res, next) => {
  console.error(err.stack);
  res.status(500).json({
    status: 'error',
    message: 'Internal server error',
    error: process.env.NODE_ENV === 'development' ? err.message : undefined
  });
});

// 404 handler
app.use('*', (req, res) => {
  res.status(404).json({
    status: 'error',
    message: 'Endpoint not found'
  });
});

// Initialize database and start server
async function startServer() {
  try {
    await initializeDatabase();
    await seedDatabase();
    
    app.listen(PORT, () => {
      console.log(`🚀 AYUSH-ICD11 Integration API running on http://localhost:${PORT}`);
      console.log(`📚 API Documentation available at http://localhost:${PORT}/docs`);
      console.log(`❤️  Health check at http://localhost:${PORT}/health`);
    });
  } catch (error) {
    console.error('Failed to start server:', error);
    process.exit(1);
  }
}

startServer();