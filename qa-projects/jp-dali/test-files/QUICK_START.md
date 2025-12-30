# Quick Start - File Upload Testing

## Files Available

✅ **death-certificate-sample.jpg** - Valid JPG file (7.0 KB)
- Use for: TC-092 (JPG upload test)
- Status: Ready to use

✅ **invalid-file.pdf** - Invalid format file (470 bytes)  
- Use for: TC-095 (Invalid format rejection test)
- Status: Ready to use

## Files Still Needed

⚠️ **death-certificate-sample.png** - Valid PNG file
- Use for: TC-093 (PNG upload test)
- Action: Upload a PNG file manually or create using script

⚠️ **death-certificate-large.jpg** - Large file (> 10MB)
- Use for: TC-094 (File size validation test)
- Action: Create a large JPG file (> 10MB) or use existing large image

## How to Use

1. **For TC-092 (JPG Upload)**:
   - Use `death-certificate-sample.jpg` ✅

2. **For TC-093 (PNG Upload)**:
   - Upload a PNG file to this folder
   - Or rename existing image to `.png` extension

3. **For TC-094 (Size Validation)**:
   - Need a file larger than 10MB
   - Can create by duplicating existing file multiple times:
     ```bash
     # Create large file (if needed)
     cat death-certificate-sample.jpg death-certificate-sample.jpg > temp.jpg
     # Repeat until > 10MB
     ```

4. **For TC-095 (Invalid Format)**:
   - Use `invalid-file.pdf` ✅

## Manual Testing Steps

1. Navigate to Deceased Information Input page
2. Click file upload button
3. Select file from `qa-projects/jp-dali/test-files/` folder
4. Verify upload behavior matches expected result

## Location

Test files are located at: `qa-projects/jp-dali/test-files/`

This folder is shared between Admin and User projects for file upload testing.

