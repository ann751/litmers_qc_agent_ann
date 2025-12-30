#!/bin/bash
# Script to create test files for file upload testing

echo "Creating test files for file upload testing..."

# Check if ImageMagick is installed
if ! command -v convert &> /dev/null; then
    echo "ImageMagick not found. Installing instructions:"
    echo "  macOS: brew install imagemagick"
    echo "  Ubuntu: sudo apt-get install imagemagick"
    echo ""
    echo "Alternatively, download sample images from:"
    echo "  JPG: https://via.placeholder.com/800x600.jpg"
    echo "  PNG: https://via.placeholder.com/800x600.png"
    exit 1
fi

# Create valid JPG file (~1MB)
echo "Creating death-certificate-sample.jpg..."
convert -size 1200x800 xc:#f0f0f0 \
    -pointsize 48 -fill black -gravity north -annotate +0+50 "DEATH CERTIFICATE" \
    -pointsize 24 -fill black -gravity center -annotate +0+0 "Sample Test Document\nThis is a test file for QA purposes" \
    -pointsize 18 -fill gray -gravity south -annotate +0+50 "Test File - Not a Real Document" \
    death-certificate-sample.jpg

# Create valid PNG file (~1MB)
echo "Creating death-certificate-sample.png..."
convert -size 1200x800 xc:#f0f0f0 \
    -pointsize 48 -fill black -gravity north -annotate +0+50 "DEATH CERTIFICATE" \
    -pointsize 24 -fill black -gravity center -annotate +0+0 "Sample Test Document\nThis is a test file for QA purposes" \
    -pointsize 18 -fill gray -gravity south -annotate +0+50 "Test File - Not a Real Document" \
    death-certificate-sample.png

# Create large JPG file (> 10MB)
echo "Creating death-certificate-large.jpg (> 10MB)..."
convert -size 4000x3000 xc:#f0f0f0 \
    -pointsize 200 -fill black -gravity center -annotate +0+0 "LARGE TEST FILE\nThis file exceeds size limit" \
    death-certificate-large.jpg

# Create invalid PDF file (simple text file renamed)
echo "Creating invalid-file.pdf..."
echo "This is a test file for invalid format testing" > invalid-file.pdf

echo ""
echo "Test files created successfully!"
echo ""
echo "Files created:"
ls -lh *.jpg *.png *.pdf 2>/dev/null | awk '{print "  " $9 " (" $5 ")"}'
