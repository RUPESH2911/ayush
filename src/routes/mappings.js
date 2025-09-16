const express = require('express');
const Joi = require('joi');
const {
  findMappingByTerm,
  getAllMappings,
  addMapping,
  searchMappings
} = require('../database');

const router = express.Router();

// Validation schemas
const mapTermSchema = Joi.object({
  term: Joi.string().trim().min(1).max(100).required()
});

const addMappingSchema = Joi.object({
  term: Joi.string().trim().min(1).max(100).required(),
  icd11_code: Joi.string().trim().min(1).max(20).required(),
  tm2_code: Joi.string().trim().min(1).max(20).required(),
  description: Joi.string().trim().min(1).max(500).required(),
  ayush_system: Joi.string().valid('Ayurveda', 'Yoga', 'Unani', 'Siddha', 'Homeopathy').required()
});

/**
 * @swagger
 * /api/v1/map-term:
 *   post:
 *     summary: Map AYUSH term to ICD-11 and TM2 codes
 *     tags: [Mappings]
 *     requestBody:
 *       required: true
 *       content:
 *         application/json:
 *           schema:
 *             type: object
 *             properties:
 *               term:
 *                 type: string
 *                 example: fever
 *             required:
 *               - term
 *     responses:
 *       200:
 *         description: Successfully mapped term
 *         content:
 *           application/json:
 *             schema:
 *               type: object
 *               properties:
 *                 status:
 *                   type: string
 *                   example: success
 *                 data:
 *                   type: object
 *                   properties:
 *                     term:
 *                       type: string
 *                     icd11:
 *                       type: string
 *                     tm2:
 *                       type: string
 *                     description:
 *                       type: string
 *       404:
 *         description: Term not found
 *       400:
 *         description: Invalid input
 */
router.post('/map-term', async (req, res) => {
  try {
    const { error, value } = mapTermSchema.validate(req.body);
    if (error) {
      return res.status(400).json({
        status: 'error',
        message: 'Invalid input',
        details: error.details[0].message
      });
    }

    const mapping = await findMappingByTerm(value.term);
    if (!mapping) {
      return res.status(404).json({
        status: 'error',
        message: `No mapping found for term: ${value.term}`
      });
    }

    res.json({
      status: 'success',
      data: {
        term: mapping.term,
        icd11: mapping.icd11_code,
        tm2: mapping.tm2_code,
        description: mapping.description
      }
    });
  } catch (error) {
    console.error('Error in map-term:', error);
    res.status(500).json({
      status: 'error',
      message: 'Internal server error'
    });
  }
});

/**
 * @swagger
 * /api/v1/mappings:
 *   get:
 *     summary: Get all available mappings
 *     tags: [Mappings]
 *     parameters:
 *       - in: query
 *         name: limit
 *         schema:
 *           type: integer
 *           default: 50
 *         description: Number of mappings to return
 *       - in: query
 *         name: offset
 *         schema:
 *           type: integer
 *           default: 0
 *         description: Number of mappings to skip
 *     responses:
 *       200:
 *         description: List of all mappings
 *         content:
 *           application/json:
 *             schema:
 *               type: object
 *               properties:
 *                 status:
 *                   type: string
 *                   example: success
 *                 data:
 *                   type: array
 *                   items:
 *                     type: object
 *                     properties:
 *                       id:
 *                         type: integer
 *                       term:
 *                         type: string
 *                       icd11_code:
 *                         type: string
 *                       tm2_code:
 *                         type: string
 *                       description:
 *                         type: string
 *                       ayush_system:
 *                         type: string
 */
router.get('/mappings', async (req, res) => {
  try {
    const limit = parseInt(req.query.limit) || 50;
    const offset = parseInt(req.query.offset) || 0;

    const mappings = await getAllMappings(limit, offset);
    
    res.json({
      status: 'success',
      data: mappings,
      pagination: {
        limit,
        offset,
        count: mappings.length
      }
    });
  } catch (error) {
    console.error('Error in get mappings:', error);
    res.status(500).json({
      status: 'error',
      message: 'Internal server error'
    });
  }
});

/**
 * @swagger
 * /api/v1/add-mapping:
 *   post:
 *     summary: Add a new mapping
 *     tags: [Mappings]
 *     requestBody:
 *       required: true
 *       content:
 *         application/json:
 *           schema:
 *             type: object
 *             properties:
 *               term:
 *                 type: string
 *                 example: migraine
 *               icd11_code:
 *                 type: string
 *                 example: 8A80.2
 *               tm2_code:
 *                 type: string
 *                 example: TM011
 *               description:
 *                 type: string
 *                 example: Ayurvedic treatment for migraine using Brahmi and Shankhpushpi
 *               ayush_system:
 *                 type: string
 *                 enum: [Ayurveda, Yoga, Unani, Siddha, Homeopathy]
 *                 example: Ayurveda
 *             required:
 *               - term
 *               - icd11_code
 *               - tm2_code
 *               - description
 *               - ayush_system
 *     responses:
 *       201:
 *         description: Mapping created successfully
 *       400:
 *         description: Invalid input or term already exists
 */
router.post('/add-mapping', async (req, res) => {
  try {
    const { error, value } = addMappingSchema.validate(req.body);
    if (error) {
      return res.status(400).json({
        status: 'error',
        message: 'Invalid input',
        details: error.details[0].message
      });
    }

    // Check if term already exists
    const existingMapping = await findMappingByTerm(value.term);
    if (existingMapping) {
      return res.status(400).json({
        status: 'error',
        message: `Term '${value.term}' already exists`
      });
    }

    const newMapping = await addMapping(value);
    
    res.status(201).json({
      status: 'success',
      message: 'Mapping created successfully',
      data: {
        term: newMapping.term,
        icd11: newMapping.icd11_code,
        tm2: newMapping.tm2_code,
        description: newMapping.description
      }
    });
  } catch (error) {
    console.error('Error in add-mapping:', error);
    if (error.code === 'SQLITE_CONSTRAINT_UNIQUE') {
      res.status(400).json({
        status: 'error',
        message: 'Term already exists'
      });
    } else {
      res.status(500).json({
        status: 'error',
        message: 'Internal server error'
      });
    }
  }
});

/**
 * @swagger
 * /api/v1/search:
 *   get:
 *     summary: Search mappings by term, description, or AYUSH system
 *     tags: [Mappings]
 *     parameters:
 *       - in: query
 *         name: q
 *         required: true
 *         schema:
 *           type: string
 *         description: Search query
 *       - in: query
 *         name: limit
 *         schema:
 *           type: integer
 *           default: 20
 *         description: Number of results to return
 *     responses:
 *       200:
 *         description: Search results
 *       400:
 *         description: Missing search query
 */
router.get('/search', async (req, res) => {
  try {
    const searchQuery = req.query.q;
    const limit = parseInt(req.query.limit) || 20;

    if (!searchQuery) {
      return res.status(400).json({
        status: 'error',
        message: 'Search query parameter "q" is required'
      });
    }

    const results = await searchMappings(searchQuery, limit);
    
    res.json({
      status: 'success',
      data: results,
      search: {
        query: searchQuery,
        count: results.length
      }
    });
  } catch (error) {
    console.error('Error in search:', error);
    res.status(500).json({
      status: 'error',
      message: 'Internal server error'
    });
  }
});

module.exports = router;