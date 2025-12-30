# Test Files for File Upload Testing

## Purpose
This folder contains test files for manual testing of file upload functionality, shared between Admin and User projects.

**Location**: `qa-projects/jp-dali/test-files/`

**Used by**:
- User project: Death certificate image upload (TC-092, TC-093, TC-094, TC-095)
- Admin project: File upload features (if any)

## File List

### Valid Test Files

1. **death-certificate-sample.jpg** ✅ (Available)
   - Format: JPG/JPEG
   - Size: 7.0 KB (243x148 pixels)
   - Purpose: Test valid JPG file upload
   - Usage: TC-092
   - **Note**: File đã được upload manual vào folder

2. **death-certificate-sample.png**
   - Format: PNG
   - Size: < 5MB (recommended: ~500KB - 2MB)
   - Purpose: Test valid PNG file upload
   - Usage: TC-093
   - **Status**: Cần tạo hoặc upload manual

### Invalid Test Files (for validation testing)

3. **death-certificate-large.jpg**
   - Format: JPG
   - Size: > 10MB (or > max allowed size)
   - Purpose: Test file size validation
   - Usage: TC-094
   - **Status**: Cần tạo file lớn hơn 10MB

4. **invalid-file.pdf** ✅ (Available)
   - Format: PDF (invalid format)
   - Size: 470 bytes
   - Purpose: Test file type validation
   - Usage: TC-095
   - **Note**: File đã được tạo tự động

## How to Create Test Files

### Option 1: Use Sample Images
1. Download sample images from:
   - https://via.placeholder.com/800x600.jpg (JPG)
   - https://via.placeholder.com/800x600.png (PNG)
2. Rename and save to this folder

### Option 2: Create Test Images
```bash
# Create a simple JPG test file (requires ImageMagick)
convert -size 800x600 xc:white -pointsize 72 -fill black -gravity center -annotate +0+0 "Test Certificate" test.jpg

# Create a simple PNG test file
convert -size 800x600 xc:white -pointsize 72 -fill black -gravity center -annotate +0+0 "Test Certificate" test.png

# Create a large file (> 10MB)
convert -size 4000x3000 xc:white -pointsize 200 -fill black -gravity center -annotate +0+0 "Large Test File" large.jpg
```

### Option 3: Use Real Sample Documents
- Use actual sample death certificates (if available)
- Ensure they are anonymized/test data only
- Do NOT use real personal information

## Manual Testing Checklist

When testing file upload functionality:

### TC-092: JPG Upload
- [ ] Navigate to Deceased Information Input page
- [ ] Click file upload button
- [ ] Select `death-certificate-sample.jpg`
- [ ] Verify file is accepted
- [ ] Verify file name/preview is displayed
- [ ] Verify file can be removed/replaced

### TC-093: PNG Upload
- [ ] Navigate to Deceased Information Input page
- [ ] Click file upload button
- [ ] Select `death-certificate-sample.png`
- [ ] Verify file is accepted
- [ ] Verify file name/preview is displayed

### TC-094: File Size Validation
- [ ] Navigate to Deceased Information Input page
- [ ] Click file upload button
- [ ] Select `death-certificate-large.jpg` (> 10MB)
- [ ] Verify error message appears
- [ ] Verify error message indicates max file size (e.g., "File size must be less than 10MB")
- [ ] Verify file is NOT uploaded

### TC-095: Invalid File Type
- [ ] Navigate to Deceased Information Input page
- [ ] Click file upload button
- [ ] Select `invalid-file.pdf`
- [ ] Verify error message appears
- [ ] Verify error message indicates allowed file types (e.g., "Only JPG and PNG files are allowed")
- [ ] Verify file is NOT uploaded

## Notes

- All test files should be anonymized/test data only
- Do NOT commit real personal documents
- File sizes should match requirements from PRD/test cases
- Update this README if file requirements change
