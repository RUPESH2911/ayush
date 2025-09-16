const sqlite3 = require('sqlite3').verbose();
const path = require('path');

const DB_PATH = path.join(__dirname, '..', 'ayush_mappings.db');
let db;

// Initialize database connection
function initializeDatabase() {
  return new Promise((resolve, reject) => {
    db = new sqlite3.Database(DB_PATH, (err) => {
      if (err) {
        console.error('Error opening database:', err);
        reject(err);
      } else {
        console.log('Connected to SQLite database');
        createTables().then(resolve).catch(reject);
      }
    });
  });
}

// Create tables
function createTables() {
  return new Promise((resolve, reject) => {
    const createTableSQL = `
      CREATE TABLE IF NOT EXISTS ayush_mappings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        term TEXT NOT NULL UNIQUE,
        icd11_code TEXT NOT NULL,
        tm2_code TEXT NOT NULL,
        description TEXT NOT NULL,
        ayush_system TEXT NOT NULL,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
      )
    `;

    db.run(createTableSQL, (err) => {
      if (err) {
        console.error('Error creating table:', err);
        reject(err);
      } else {
        console.log('Database tables created successfully');
        resolve();
      }
    });
  });
}

// Seed database with initial data
function seedDatabase() {
  return new Promise((resolve, reject) => {
    const seedData = [
      {
        term: 'fever',
        icd11_code: '1C62.Z',
        tm2_code: 'TM001',
        description: 'Ayurvedic treatment for fever using Tulsi, Giloy and other herbs',
        ayush_system: 'Ayurveda'
      },
      {
        term: 'headache',
        icd11_code: '8A80.1',
        tm2_code: 'TM002',
        description: 'Unani treatment for headache using Roghan Badam and head massage',
        ayush_system: 'Unani'
      },
      {
        term: 'joint pain',
        icd11_code: 'FB56.2',
        tm2_code: 'TM003',
        description: 'Siddha treatment for joint pain using Nirgundi and Rasna',
        ayush_system: 'Siddha'
      },
      {
        term: 'anxiety',
        icd11_code: '6B00',
        tm2_code: 'TM004',
        description: 'Homeopathic treatment for anxiety using Aconitum and Argentum nitricum',
        ayush_system: 'Homeopathy'
      },
      {
        term: 'insomnia',
        icd11_code: '7A00.0',
        tm2_code: 'TM005',
        description: 'Yoga therapy for insomnia including pranayama and meditation',
        ayush_system: 'Yoga'
      },
      {
        term: 'diabetes',
        icd11_code: '5A10',
        tm2_code: 'TM006',
        description: 'Ayurvedic management of diabetes using Karela, Jamun and lifestyle modifications',
        ayush_system: 'Ayurveda'
      },
      {
        term: 'hypertension',
        icd11_code: 'BA00',
        tm2_code: 'TM007',
        description: 'Unani treatment for hypertension using Arjuna and dietary regulations',
        ayush_system: 'Unani'
      },
      {
        term: 'asthma',
        icd11_code: 'CA23',
        tm2_code: 'TM008',
        description: 'Siddha treatment for asthma using Adathodai and breathing exercises',
        ayush_system: 'Siddha'
      },
      {
        term: 'depression',
        icd11_code: '6A70',
        tm2_code: 'TM009',
        description: 'Homeopathic treatment for depression using Natrum muriaticum and counseling',
        ayush_system: 'Homeopathy'
      },
      {
        term: 'back pain',
        icd11_code: 'ME84.2',
        tm2_code: 'TM010',
        description: 'Yoga therapy for back pain including specific asanas and strengthening exercises',
        ayush_system: 'Yoga'
      }
    ];

    // Check if data already exists
    db.get('SELECT COUNT(*) as count FROM ayush_mappings', (err, row) => {
      if (err) {
        reject(err);
        return;
      }

      if (row.count > 0) {
        console.log('Database already seeded');
        resolve();
        return;
      }

      // Insert seed data
      const insertSQL = `
        INSERT INTO ayush_mappings (term, icd11_code, tm2_code, description, ayush_system)
        VALUES (?, ?, ?, ?, ?)
      `;

      let completed = 0;
      seedData.forEach((data) => {
        db.run(insertSQL, [data.term, data.icd11_code, data.tm2_code, data.description, data.ayush_system], (err) => {
          if (err) {
            console.error('Error inserting seed data:', err);
          }
          completed++;
          if (completed === seedData.length) {
            console.log('Database seeded successfully');
            resolve();
          }
        });
      });
    });
  });
}

// Database query functions
function findMappingByTerm(term) {
  return new Promise((resolve, reject) => {
    const sql = 'SELECT * FROM ayush_mappings WHERE LOWER(term) = LOWER(?)';
    db.get(sql, [term], (err, row) => {
      if (err) {
        reject(err);
      } else {
        resolve(row);
      }
    });
  });
}

function getAllMappings(limit = 50, offset = 0) {
  return new Promise((resolve, reject) => {
    const sql = 'SELECT * FROM ayush_mappings ORDER BY term LIMIT ? OFFSET ?';
    db.all(sql, [limit, offset], (err, rows) => {
      if (err) {
        reject(err);
      } else {
        resolve(rows);
      }
    });
  });
}

function addMapping(mappingData) {
  return new Promise((resolve, reject) => {
    const sql = `
      INSERT INTO ayush_mappings (term, icd11_code, tm2_code, description, ayush_system)
      VALUES (?, ?, ?, ?, ?)
    `;
    
    db.run(sql, [
      mappingData.term,
      mappingData.icd11_code,
      mappingData.tm2_code,
      mappingData.description,
      mappingData.ayush_system
    ], function(err) {
      if (err) {
        reject(err);
      } else {
        resolve({ id: this.lastID, ...mappingData });
      }
    });
  });
}

function searchMappings(searchTerm, limit = 20) {
  return new Promise((resolve, reject) => {
    const sql = `
      SELECT * FROM ayush_mappings 
      WHERE LOWER(term) LIKE LOWER(?) 
         OR LOWER(description) LIKE LOWER(?) 
         OR LOWER(ayush_system) LIKE LOWER(?)
      ORDER BY term LIMIT ?
    `;
    const searchPattern = `%${searchTerm}%`;
    
    db.all(sql, [searchPattern, searchPattern, searchPattern, limit], (err, rows) => {
      if (err) {
        reject(err);
      } else {
        resolve(rows);
      }
    });
  });
}

module.exports = {
  initializeDatabase,
  seedDatabase,
  findMappingByTerm,
  getAllMappings,
  addMapping,
  searchMappings
};