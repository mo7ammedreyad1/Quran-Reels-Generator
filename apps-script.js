/**
 * 🎬 Quran Reels Generator - Google Apps Script
 * 
 * This script handles uploading videos to Google Drive
 * without OAuth authentication - just deploy as Web App!
 * 
 * HOW TO USE:
 * 1. Open https://script.google.com/
 * 2. Create new project
 * 3. Paste this code
 * 4. Deploy → New Deployment → Web App
 * 5. Set "Execute as: Me"
 * 6. Set "Who has access: Anyone"
 * 7. Copy the Web App URL
 * 8. Add URL to .env file
 * 
 * Author: Arabian AI School
 * License: Free for personal use
 */

/**
 * Main handler for POST requests
 * 
 * @param {Object} e - Event object containing request data
 * @returns {ContentService.TextOutput} JSON response
 */
function doPost(e) {
  try {
    Logger.log('📥 Received upload request');
    
    // Parse incoming data
    const data = JSON.parse(e.postData.contents);
    const filename = data.filename;
    const surahName = data.surah;
    const videoDataHex = data.data;
    
    Logger.log(`📄 Filename: ${filename}`);
    Logger.log(`📖 Surah: ${surahName}`);
    Logger.log(`📊 Data size: ${videoDataHex.length / 2} bytes`);
    
    // Convert hex string back to bytes
    const videoData = hexToBytes(videoDataHex);
    const blob = Utilities.newBlob(videoData, 'video/mp4', filename);
    
    Logger.log('✅ Blob created successfully');
    
    // Get or create main "quran" folder
    const mainFolder = getOrCreateFolder('quran');
    Logger.log(`📁 Main folder ID: ${mainFolder.getId()}`);
    
    // Get or create surah subfolder
    const surahFolder = getOrCreateFolder(surahName, mainFolder);
    Logger.log(`📁 Surah folder ID: ${surahFolder.getId()}`);
    
    // Upload file
    const file = surahFolder.createFile(blob);
    Logger.log(`✅ File uploaded: ${file.getId()}`);
    
    // Make file shareable (optional - remove if you want private files)
    file.setSharing(DriveApp.Access.ANYONE_WITH_LINK, DriveApp.Permission.VIEW);
    
    // Get file URL
    const fileUrl = file.getUrl();
    const downloadUrl = `https://drive.google.com/uc?export=download&id=${file.getId()}`;
    
    Logger.log(`🔗 File URL: ${fileUrl}`);
    
    // Return success response
    return ContentService.createTextOutput(JSON.stringify({
      success: true,
      message: 'تم رفع الفيديو بنجاح',
      url: fileUrl,
      downloadUrl: downloadUrl,
      fileId: file.getId(),
      filename: filename,
      surah: surahName,
      folderId: surahFolder.getId()
    })).setMimeType(ContentService.MimeType.JSON);
    
  } catch (error) {
    Logger.log(`❌ Error: ${error.toString()}`);
    
    // Return error response
    return ContentService.createTextOutput(JSON.stringify({
      success: false,
      error: error.toString(),
      message: 'فشل رفع الفيديو'
    })).setMimeType(ContentService.MimeType.JSON);
  }
}

/**
 * Handler for GET requests (for testing)
 * 
 * @returns {HtmlService.HtmlOutput} Test page
 */
function doGet() {
  const html = `
    <!DOCTYPE html>
    <html dir="rtl" lang="ar">
    <head>
      <meta charset="UTF-8">
      <meta name="viewport" content="width=device-width, initial-scale=1.0">
      <title>Quran Reels - Google Drive Integration</title>
      <style>
        body {
          font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
          max-width: 800px;
          margin: 50px auto;
          padding: 30px;
          background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
          border-radius: 15px;
          box-shadow: 0 10px 40px rgba(0,0,0,0.3);
          color: white;
        }
        h1 {
          text-align: center;
          margin-bottom: 10px;
          font-size: 2.5rem;
        }
        .subtitle {
          text-align: center;
          opacity: 0.9;
          margin-bottom: 30px;
          font-size: 1.1rem;
        }
        .status {
          background: rgba(255,255,255,0.1);
          padding: 20px;
          border-radius: 10px;
          margin: 20px 0;
          backdrop-filter: blur(10px);
        }
        .status-item {
          display: flex;
          justify-content: space-between;
          padding: 10px 0;
          border-bottom: 1px solid rgba(255,255,255,0.1);
        }
        .status-item:last-child {
          border-bottom: none;
        }
        .badge {
          background: #4CAF50;
          padding: 5px 15px;
          border-radius: 20px;
          font-weight: bold;
        }
        .info {
          background: rgba(255,255,255,0.2);
          padding: 15px;
          border-radius: 8px;
          margin-top: 20px;
          font-size: 0.95rem;
          line-height: 1.8;
        }
        .code {
          background: #1a1a1a;
          color: #4CAF50;
          padding: 15px;
          border-radius: 8px;
          font-family: 'Courier New', monospace;
          overflow-x: auto;
          margin-top: 10px;
          direction: ltr;
        }
        .icon {
          font-size: 3rem;
          text-align: center;
          margin: 20px 0;
        }
        .footer {
          text-align: center;
          margin-top: 30px;
          opacity: 0.8;
          font-size: 0.9rem;
        }
      </style>
    </head>
    <body>
      <div class="icon">☁️</div>
      <h1>Quran Reels Generator</h1>
      <p class="subtitle">Google Drive Integration</p>
      
      <div class="status">
        <div class="status-item">
          <span>حالة السكريبت:</span>
          <span class="badge">✅ يعمل بنجاح</span>
        </div>
        <div class="status-item">
          <span>الإصدار:</span>
          <span>v1.0.0</span>
        </div>
        <div class="status-item">
          <span>التاريخ:</span>
          <span>${new Date().toLocaleDateString('ar-SA')}</span>
        </div>
      </div>
      
      <div class="info">
        <strong>📋 التعليمات:</strong>
        <ol style="margin-top: 10px; padding-right: 20px;">
          <li>انسخ رابط هذه الصفحة (Web App URL)</li>
          <li>افتح ملف <code>.env</code> في مشروع Python</li>
          <li>أضف السطر التالي:</li>
        </ol>
        <div class="code">
GOOGLE_APPS_SCRIPT_URL=رابط_هذه_الصفحة_هنا
        </div>
      </div>
      
      <div class="info">
        <strong>🔧 كيفية الحصول على Web App URL:</strong>
        <ol style="margin-top: 10px; padding-right: 20px;">
          <li>اضغط على <strong>Deploy</strong> → <strong>Manage Deployments</strong></li>
          <li>انسخ الرابط من <strong>Web App URL</strong></li>
          <li>الصق الرابط في ملف <code>.env</code></li>
        </ol>
      </div>
      
      <div class="footer">
        💝 تم التطوير بواسطة Arabian AI School<br>
        🤲 اللهم اجعله صدقة جارية
      </div>
    </body>
    </html>
  `;
  
  return HtmlService.createHtmlOutput(html);
}

/**
 * Get existing folder or create new one
 * 
 * @param {string} folderName - Name of folder to find/create
 * @param {Folder} [parentFolder] - Parent folder (optional, defaults to root)
 * @returns {Folder} The folder object
 */
function getOrCreateFolder(folderName, parentFolder) {
  try {
    const parent = parentFolder || DriveApp.getRootFolder();
    
    // Search for existing folder
    const folders = parent.getFoldersByName(folderName);
    
    if (folders.hasNext()) {
      Logger.log(`📁 Found existing folder: ${folderName}`);
      return folders.next();
    } else {
      Logger.log(`📁 Creating new folder: ${folderName}`);
      return parent.createFolder(folderName);
    }
  } catch (error) {
    Logger.log(`❌ Error in getOrCreateFolder: ${error}`);
    throw error;
  }
}

/**
 * Convert hex string to byte array
 * 
 * @param {string} hexString - Hex encoded string
 * @returns {number[]} Byte array
 */
function hexToBytes(hexString) {
  const bytes = [];
  for (let i = 0; i < hexString.length; i += 2) {
    bytes.push(parseInt(hexString.substr(i, 2), 16));
  }
  return bytes;
}

/**
 * Test function - can be run from Script Editor
 * Tests folder creation and basic functionality
 */
function testScript() {
  Logger.log('🧪 Running test...');
  
  try {
    // Test folder creation
    const mainFolder = getOrCreateFolder('quran');
    Logger.log(`✅ Main folder created/found: ${mainFolder.getId()}`);
    
    const testFolder = getOrCreateFolder('الفاتحة', mainFolder);
    Logger.log(`✅ Test surah folder created/found: ${testFolder.getId()}`);
    
    // Create test file
    const testContent = 'This is a test file from Quran Reels Generator';
    const testBlob = Utilities.newBlob(testContent, 'text/plain', 'test.txt');
    const testFile = testFolder.createFile(testBlob);
    
    Logger.log(`✅ Test file created: ${testFile.getId()}`);
    Logger.log(`🔗 File URL: ${testFile.getUrl()}`);
    
    // Clean up test file
    testFile.setTrashed(true);
    Logger.log('🗑️ Test file moved to trash');
    
    Logger.log('✅ All tests passed!');
    
    return {
      success: true,
      message: 'All tests passed successfully!',
      mainFolderId: mainFolder.getId(),
      testFolderId: testFolder.getId()
    };
    
  } catch (error) {
    Logger.log(`❌ Test failed: ${error}`);
    return {
      success: false,
      error: error.toString()
    };
  }
}

/**
 * Get statistics about uploaded videos
 * Can be called from Python or manually
 * 
 * @returns {Object} Statistics object
 */
function getStats() {
  try {
    const mainFolder = getOrCreateFolder('quran');
    const subfolders = mainFolder.getFolders();
    
    let totalFiles = 0;
    let totalSize = 0;
    const surahStats = [];
    
    while (subfolders.hasNext()) {
      const subfolder = subfolders.next();
      const files = subfolder.getFiles();
      let surahFileCount = 0;
      let surahSize = 0;
      
      while (files.hasNext()) {
        const file = files.next();
        surahFileCount++;
        surahSize += file.getSize();
      }
      
      if (surahFileCount > 0) {
        totalFiles += surahFileCount;
        totalSize += surahSize;
        surahStats.push({
          name: subfolder.getName(),
          files: surahFileCount,
          size: surahSize
        });
      }
    }
    
    return {
      success: true,
      totalFiles: totalFiles,
      totalSizeMB: (totalSize / 1024 / 1024).toFixed(2),
      surahStats: surahStats,
      mainFolderId: mainFolder.getId(),
      mainFolderUrl: mainFolder.getUrl()
    };
    
  } catch (error) {
    Logger.log(`❌ Error getting stats: ${error}`);
    return {
      success: false,
      error: error.toString()
    };
  }
}

/**
 * Clean up old files (optional - use with caution!)
 * Removes files older than specified days
 * 
 * @param {number} daysOld - Files older than this will be deleted
 * @returns {Object} Cleanup results
 */
function cleanupOldFiles(daysOld = 30) {
  try {
    const mainFolder = getOrCreateFolder('quran');
    const cutoffDate = new Date();
    cutoffDate.setDate(cutoffDate.getDate() - daysOld);
    
    let deletedCount = 0;
    let deletedSize = 0;
    
    const subfolders = mainFolder.getFolders();
    
    while (subfolders.hasNext()) {
      const subfolder = subfolders.next();
      const files = subfolder.getFiles();
      
      while (files.hasNext()) {
        const file = files.next();
        const fileDate = file.getDateCreated();
        
        if (fileDate < cutoffDate) {
          deletedSize += file.getSize();
          file.setTrashed(true);
          deletedCount++;
          Logger.log(`🗑️ Deleted: ${file.getName()}`);
        }
      }
    }
    
    return {
      success: true,
      message: `Deleted ${deletedCount} files older than ${daysOld} days`,
      deletedCount: deletedCount,
      freedSpaceMB: (deletedSize / 1024 / 1024).toFixed(2)
    };
    
  } catch (error) {
    Logger.log(`❌ Cleanup error: ${error}`);
    return {
      success: false,
      error: error.toString()
    };
  }
}

/**
 * List all files in quran folder
 * 
 * @returns {Object} List of files
 */
function listAllFiles() {
  try {
    const mainFolder = getOrCreateFolder('quran');
    const allFiles = [];
    
    const subfolders = mainFolder.getFolders();
    
    while (subfolders.hasNext()) {
      const subfolder = subfolders.next();
      const files = subfolder.getFiles();
      
      while (files.hasNext()) {
        const file = files.next();
        allFiles.push({
          name: file.getName(),
          surah: subfolder.getName(),
          url: file.getUrl(),
          size: file.getSize(),
          created: file.getDateCreated(),
          id: file.getId()
        });
      }
    }
    
    return {
      success: true,
      count: allFiles.length,
      files: allFiles
    };
    
  } catch (error) {
    Logger.log(`❌ Error listing files: ${error}`);
    return {
      success: false,
      error: error.toString()
    };
  }
}

// ==========================================
// 📝 DEPLOYMENT INSTRUCTIONS
// ==========================================

/**
 * DEPLOYMENT STEPS:
 * 
 * 1. Open Google Apps Script Editor: https://script.google.com/
 * 2. Create New Project
 * 3. Delete default code and paste this entire file
 * 4. Save project (Ctrl+S) with name "Quran Reels Uploader"
 * 5. Click Deploy → New Deployment
 * 6. Select type: Web App
 * 7. Settings:
 *    - Description: Quran Reels Video Uploader
 *    - Execute as: Me (your email)
 *    - Who has access: Anyone
 * 8. Click Deploy
 * 9. Copy the Web App URL
 * 10. Paste URL in .env file:
 *     GOOGLE_APPS_SCRIPT_URL=your_url_here
 * 
 * TESTING:
 * - Run testScript() function from editor to verify setup
 * - Visit Web App URL in browser to see status page
 * 
 * TROUBLESHOOTING:
 * - If "Authorization required" appears, click Review Permissions
 * - Choose your Google account
 * - Click Advanced → Go to [Project Name] (unsafe)
 * - Click Allow
 * 
 * NOTES:
 * - Files are uploaded to: Google Drive/quran/[Surah Name]/
 * - Files are automatically organized by Surah
 * - Files are shareable via link (can be changed in code)
 * - No OAuth needed - just deploy once!
 * 
 * PRIVACY:
 * - Only you can see/manage the files
 * - Share links can be disabled in code
 * - All uploads go to YOUR Google Drive
 */

Logger.log('✅ Google Apps Script loaded successfully!');
Logger.log('📚 Quran Reels Generator - Drive Integration Ready');
Logger.log('🤲 اللهم تقبل منا واجعله صدقة جارية');
