# Liflow Customer - Product Requirements Document (PRD)

## Overview
- **Project Description**: Liflow Customer-facing Application
- **Target Audience**: End users/customers using the Liflow e-commerce platform
- **Core Value**: User-friendly customer experience for browsing, purchasing products, managing account, and accessing content

---

## Page Structure

### 1. Sign Up (회원가입)
- **Path**: `/signup` or `/register` or `/sign-up`
- **Purpose**: Allow new users to create an account
- **Description**: User registration form with validation and terms acceptance
- **Figma Design**: https://www.figma.com/design/fwLlrADKKIirWhAk639qEu/Liflow?node-id=146-294&t=A0yFvtMcQWMbGWwC-0

#### Key Features:

**1.1 Sign Up Form Fields**
- **Email**: Text input field
- **Password**: Password input field
- **Verify Password**: Password confirmation input field
- **Name**: Text input field
- **Phone**: Text input field (11 digits)
- **Terms of Use**: Checkbox (Required)
- **Privacy Policy**: Checkbox (Required)
- **Sign Up Button**: Submit button

**1.2 Form Validation**

**Email Validation**:
- Required field
- Must be valid email format
- Must be unique (no duplicate emails)
- Error messages:
  - Invalid format → "Invalid email"
  - Duplicate → "Email already exists"

**Password Validation**:
- Required field
- Minimum 8 characters
- Must contain combination of:
  - English letters
  - Numbers
  - Special characters
- Error message: Display appropriate meaning when validation fails

**Verify Password Validation**:
- Required field
- Must match Password field
- Error message: Display appropriate meaning when passwords don't match

**Name Validation**:
- Required field
- Error message: Display appropriate meaning when validation fails

**Phone Validation**:
- Required field
- Must be exactly 11 digits (numbers only)
- Error message: Display appropriate meaning when validation fails

**Terms and Privacy Validation**:
- **Agree to Terms of Use**: Required checkbox
  - Unchecked → Cannot submit
  - Checked → Can submit
- **Agree to Privacy Policy**: Required checkbox
  - Unchecked → Cannot submit
  - Checked → Can submit
- **Full Agreement**: Clicking "Full Agreement" checks both Terms and Privacy Policy checkboxes

**1.3 Form Behavior**
- **Button State**:
  - All required fields empty → Sign Up button disabled
  - All required fields filled and valid → Sign Up button enabled
- **Submit Action**:
  - Clicking Sign Up button with valid inputs → Account created, password hashed, confirmation shown
  - Clicking Sign Up button with duplicate email → Error message shown, no new account created
- **Cancel/Leave**:
  - Cancel or leave page → No account created
  - Changes are discarded

---

### 2. Login (로그인)
- **Path**: `/login` or `/signin`
- **Purpose**: Allow existing users to authenticate and access their account
- **Description**: User login form with email/password authentication

#### Key Features:

**2.1 Login Form Fields**
- **Email**: Text input field
- **Password**: Password input field
- **Login Button**: Submit button

**2.2 Form Validation**

**Email Validation**:
- Required field
- Must be valid email format
- Error message: Display appropriate meaning when validation fails

**Password Validation**:
- Required field
- Error message: Display appropriate meaning when validation fails

**2.3 Form Behavior**
- **Button State**:
  - Email or Password empty → Login button disabled
  - Both fields filled → Login button enabled
- **Submit Action**:
  - Valid credentials → User authenticated, session created, redirected to home/dashboard
  - Invalid credentials → Error message shown, user remains on login page
- **Error Handling**:
  - Invalid email format → Show error message
  - Incorrect password → Show error message
  - Account not found → Show error message

---

### 3. Home Page (홈페이지)
- **Path**: `/` or `/home`
- **Purpose**: Main landing page displaying featured content, products, and navigation
- **Description**: Customer home page with product listings, banners, categories, and quick access to key features

#### Key Features:

**3.1 Header / Navigation**
- **Logo**: Brand logo displayed on the left side
- **Navigation Menu**: Text links (Main, Service Intro, This week's hot deals)
- **Utility Icons**: Search icon, user account icon
- **User Actions**: "Log in" text link (if not logged in), Account menu (if logged in)
- **Cart Icon**: Shopping cart icon (if applicable)

**3.2 Hero Section / Main Banner**
- **Banner Display**: Large promotional banner spanning full width
- **Banner Background**: Main promotional image (e.g., food/cooking images)
- **Promotional Text**: Overlaid text on banner image
- **Featured Product Card** (Right side of banner):
  - **Product Name**: Product title
  - **Rating**: Rating display (e.g., "4.9 / 750 reviews")
  - **Price**: Original price (strikethrough) and current discounted price
  - **Action Button**: "Go to purchase" button (CTA)
- **Decorative Elements**: Optional decorative images/elements
- **Navigation**: Previous/Next buttons, indicators (if carousel)
- **Auto-play**: Optional auto-rotation of banners

**3.3 This Week's Hot Deals Section**
- **Section Title**: "🔥 This week's hot deals"
- **Subtitle**: "Discover our most popular special offers right now."
- **View All Link**: "View All" link on the right
- **Product Carousel**: Horizontal scrollable section
- **Product Cards**:
  - **HOT Badge**: "HOT" badge displayed on top-left of each card
  - **Product Image**: Product thumbnail
  - **Product Name**: Product title
  - **Rating**: Rating display (e.g., "4.8 / 134 reviews")
  - **Price**: Original price (strikethrough) and discounted price
- **Scrollable**: Horizontal scrolling to view more products

**3.4 Jjuwang Recipe Section**
- **Section Title**: "🍳 Juwang Recipe"
- **Subtitle**: "Share your delicious recipes for Juwang products (500 points for recipe approval)."
- **View All Link**: "View All" link on the right
- **Recipe Cards**: Horizontal scrollable section
- **Recipe Card Display**:
  - **Category Tag**: "recipe" category badge/tag
  - **Recipe Image**: Recipe thumbnail
  - **Recipe Title**: Recipe name
  - **Recipe Description**: Brief description of recipe
- **Action Button**: "Create a recipe" button below recipes
- **Scrollable**: Horizontal scrolling to view more recipes

**3.5 Market Section**
- **Section Title**: "🛒 Market"
- **Subtitle**: "Check out the products we proudly introduce to you."
- **Filters**: Filter buttons (e.g., "entire", "livestock", "fisheries", "side dish")
- **Search Bar**: Search input with placeholder "Q Search by product name or brand..."
- **Product Grid**: Grid layout displaying products
  - **Large Product Card** (Featured):
    - Product image
    - Product title
    - Product description
    - "See more details" button
  - **Standard Product Cards**:
    - Product image
    - Product name
    - Rating (e.g., "4.8 / 13 reviews")
    - Price
- **View More Link**: "View more products on the product page →" link below grid

**3.6 Community Section**
- **Section Title**: "Juwang Mall Community"
- **Subtitle**: "Recipe sharing, price information."
- **Visual Elements**: Product images, icons (gift box, chat bubble)

**3.7 Footer**
- **Three Column Layout**:
  - **Column 1 - Company Info**:
    - Company name
    - CEO name
    - Business Registration Number
    - Mail Order Business Registration Number
  - **Column 2 - Customer Service Center**:
    - Phone number (e.g., "1577-1234")
    - Operating hours (e.g., "Weekdays 09:00-18:00")
    - Email address
  - **Column 3 - Shortcut Links**:
    - "About the company"
    - "Terms of Use"
    - "Privacy policy"
    - "User Guide"
- **Copyright**: "© 2025 [Company Name]. All rights reserved." at bottom

---

### 4. Service Information (서비스 정보)
- **Path**: `/services` or `/service-info` or `/about/services`
- **Purpose**: Display detailed information about services offered
- **Description**: Information page about platform services, features, and benefits

#### Key Features:

**4.1 Service Overview**
- **Service Description**: Overview of services provided
- **Service Categories**: Different types of services available
- **Benefits**: Key benefits of using the service

**4.2 Service Details**
- **Service Cards/Sections**: Individual service descriptions
- **Service Features**: Key features of each service
- **Service Pricing**: Pricing information (if applicable)
- **Service Availability**: Availability and coverage information

**4.3 Contact/Support**
- **Contact Information**: How to contact for service inquiries
- **Support Options**: Support channels (email, phone, chat)

---

### 5. Jjuwang Recipe (쭈왕 레시피)
- **Path**: `/recipes` or `/jjuwang-recipe` or `/content/recipes`
- **Purpose**: Display recipe content, cooking instructions, and related information
- **Description**: Recipe listing and detail pages with cooking instructions, ingredients, and images

#### Key Features:

**5.1 Header / Navigation**
- **Logo**: Brand logo (e.g., dark blue square icon with "Jju" text, followed by "Jjuwangmol")
- **Navigation Menu**: Links (Main, Service Introduction, Content, This week's special, Market)
- **Utility Icons** (Right side):
  - Search icon (magnifying glass)
  - Heart icon (favorites/wishlist)
  - Shopping cart icon
  - "Log in" text link (if not logged in)

**5.2 Hero Section / Main Banner**
- **Left Side**: Large, high-quality food image (e.g., Korean dish presentation)
- **Right Side - CTA Card**:
  - **Card Title**: "JUWANG RECIPE COMMUNITY" (with magnifying glass icon)
  - **Description**: "Share your delicious recipes using Jjuwang products!"
  - **Incentive Text**: "Earn 500 points when your recipe is approved" (highlighted in orange)
  - **Action Buttons**:
    - Orange button: "Create a recipe"
    - White button with dark text: "View Recipe Notice"

**5.3 Recipe Listing - Filters and Controls**
- **Category Tabs**: 
  - "entire" (All) - active/highlighted in orange
  - "recipe"
  - "Reviews"
  - "daily"
- **Sorting Dropdown**: Dropdown menu (e.g., "title") with downward arrow icon
- **Search Bar**: Text input field with placeholder "Please enter your search term..." and magnifying glass icon on the right

**5.4 Recipe Grid / Card Display**
- **Grid Layout**: Multiple recipe cards displayed in grid format
- **Recipe Card Structure**:
  - **Recipe Image**: Thumbnail image (e.g., hands holding bowl with ingredients)
  - **Category Tag/Badge**: Badge displayed on card (e.g., blue badge labeled "recipe")
  - **Recipe Title**: Recipe name (e.g., "Jjuwang Kimchi Jjigae Golden Recipe")
  - **Recipe Description**: Brief description/excerpt (may be truncated)
- **Pagination**: Navigate through recipe pages (if applicable)

**5.5 Recipe Detail View**
- **Recipe Image**: Main recipe image or image carousel
- **Recipe Title**: Recipe name
- **Recipe Information**: Author, category, date, view count, status
- **Recipe Content**: Detailed cooking instructions, steps
- **Ingredients**: List of ingredients needed
- **Products Used**: Related products that can be purchased (optional)
- **Images/Videos**: Additional images or videos (up to 5 files, each ≤ 10MB)

**5.6 Create Recipe / Recipe Writing**
- **Path**: `/recipes/create` or `/recipes/write` or `/recipe-writing`
- **Purpose**: Allow users to submit new recipes with product associations
- **Description**: Recipe creation form for users to write and submit recipes, with option to associate Jjuwangmol products

#### Key Features:

**5.6.1 Header / Navigation**
- **Logo**: Brand logo (e.g., "Jjuwangmol")
- **Navigation Menu**: Links (Main, Service Introduction, Content, This week's special, Market)
- **Utility Icons** (Right side):
  - Search icon (magnifying glass)
  - Heart icon (favorites/wishlist)
  - Shopping cart icon
  - "Log in" text link (if not logged in)

**5.6.2 Recipe Writing Form**
- **Form Title**: "Recipe writing" prominently displayed at top
- **Title Input Field**:
  - Label: "title"
  - Placeholder: "Please enter a recipe title."
  - Text input field
- **Category Selection**:
  - Label: "Category"
  - Dropdown menu with options
  - Default/Selected: "recipe"
  - Arrow indicator showing it's selectable
- **Detail Textarea**:
  - Label: "detail"
  - Large textarea field
  - Placeholder: "Enter your recipe details."
  - **Example Section**: Below textarea, shows example format:
    - "Example:"
    - "1. Prepare ingredients"
    - "2. Cook"
    - "3. Done!"
- **Products Used (Optional)**:
  - Label: "Products used (optional)"
  - Text input field (currently empty)
  - Opens product selection modal when clicked/interacted
- **Attach Image/Video**:
  - Label: "Attach image/video:"
  - Text: "Upload up to 5 files (max 10MB per file)"
  - Large, light blue rectangular area (drag-and-drop zone or upload button area)
  - Supports image and video file uploads
  - Maximum 5 files
  - Maximum 10MB per file

**5.6.3 Recipe Writing Guide**
- **Guidelines Section**: Bullet points providing guidelines:
  - "Points will be awarded"
  - "500 points will be auto" (automatically awarded when recipe is approved)
  - "Inappropriate content is prohibited"
  - "Please only post content related to recipes"

**5.6.4 Product Selection Modal**
- **Modal Title**: "Select the product you used" displayed at top
- **Instruction Text**: "Please select the Jjuwangmol product used in the recipe."
- **Close Button**: "X" icon in top right corner to close modal
- **Product Cards Grid**: Grid layout displaying product cards
  - **Product Card Structure**:
    - Product image
    - Product name (e.g., "10kg Premium", "Jjuwang Premium", "Domestic fresh fruit set")
    - Product price in "won" (e.g., "35,000 won", "12,000 won", "28,000 won")
  - **Product Examples**:
    - Various product categories (canned goods, fruits, nuts, ramen, vegetables, meat, etc.)
- **Action Buttons** (Bottom of modal):
  - **Cancel Button**: "cancellation" (grey button on left)
  - **Complete Button**: "Completed" (dark blue button on right)
- **Modal Behavior**:
  - Opens when user interacts with "Products used" field
  - User can select one or multiple products
  - Selected products are associated with the recipe
  - Modal closes when "Completed" or "cancellation" is clicked

**5.6.5 Form Submission**
- **Submit Button**: Button to submit recipe (if applicable)
- **Validation**: Form validation before submission
- **Success**: Recipe submitted and pending approval
- **Points Award**: 500 points automatically awarded when recipe is approved

**5.6.6 Footer Section**
- **Four Column Layout**:
  - **Column 1 - Company Information**:
    - CEO name
    - Business Registration Number
    - Mail Order Business Registration Number
  - **Column 2 - Customer Service Center**:
    - Phone number (e.g., "1577-1234")
    - Operating hours (e.g., "Weekdays 09:00 - 18:00")
    - Weekend/holiday information
    - Email address (e.g., "cs@juwang.com")
  - **Column 3 - Additional Information**:
    - Address (e.g., "123 Teheran-ro, Gangnam-gu, Seoul")
    - FAX number
    - Personal Information Protection Officer
  - **Column 4 - Legal/User Links**:
    - "Terms of Use"
    - "privacy policy"
    - "User Guide"
- **Copyright**: "© 2025 [Company Name]. All rights reserved." at bottom

---

### 6. This Week's Hot Deals (이번 주 핫딜)
- **Path**: `/deals` or `/hot-deals` or `/this-week-deals`
- **Purpose**: Display special offers, discounts, and promotional deals
- **Description**: Featured deals page showing current week's special offers and discounts

#### Key Features:

**6.1 Header / Navigation**
- **Logo**: Brand logo (e.g., "Jju Jjuwangmol" with square icon containing "JJU")
- **Navigation Menu**: Links (Main, Service Introduction, Content, This week's special, Market)
- **Utility Icons** (Right side):
  - Search icon (magnifying glass)
  - Heart icon (favorites/wishlist)
  - Shopping cart icon
  - "Log in" text link (if not logged in)

**6.2 Hero Section / Main Banner**
- **Banner Display**: Wide banner with gradient background (orange to red)
- **Banner Content**:
  - Flame icon
  - Main Title: "This week's special price" (large white text)
  - Subtitle: "Discover new special offers every week!" (smaller white text)

**6.3 Status Tabs**
- **Tab Options**:
  - "In progress (X)" - currently selected (light grey background, dark text) - shows count of active deals
  - "Special price schedule" (white background, grey text) - shows upcoming scheduled deals
  - "End (X)" (white background, grey text) - shows count of ended deals
- **Tab Behavior**: Clicking tabs filters deals by status

**6.4 Category Filters**
- **Filter Buttons**: Horizontal row of category filter buttons
  - "entire" (All) - currently selected (red background, white text)
  - "rice/grain" (white background, grey text)
  - "kimchi/side dish" (white background, grey text)
  - "ramen/noodles" (white background, grey text)
  - "Meat/Eggs" (white background, grey text)
- **Filter Behavior**: Clicking filter buttons filters deals by product category

**6.5 Sorting and Search**
- **Sorting Dropdown**: Dropdown menu (e.g., "Sort by latest", "Sort by popularity") with downward arrow icon
- **Search Bar**: Text input field with placeholder "Search for product name..." and magnifying glass icon on the right

**6.6 Deal Listing - Grid Display**
- **Grid Layout**: Multiple deal cards displayed in grid format
- **Deal Card Structure**:
  - **Product Image**: Prominent product image (e.g., product packaging, food items)
  - **Timer Badge**: Orange badge positioned on top-left corner of image
    - Displays countdown timer (e.g., "23:06:26", "2 days 23:06:26", "4 days 23:06:26")
    - Shows time remaining for the deal
  - **Product Title**: Product name (e.g., "10kg Premium Organic Rice", "Jjuwang Premium Kimchi 1kg")
  - **Rating**: Star rating followed by number of reviews in parentheses (e.g., "★4.8 (124)")
  - **Price Information**:
    - Original price (strikethrough)
    - Discounted price (displayed in red)
    - Red down arrow and discount amount (if applicable)
    - Example: "45,000 won 35,000 won" or single price display
- **Pagination**: Navigate through deal pages (if applicable)

**6.7 Deal Details**
- **Product Information**: Full product details for deal items
- **Discount Information**: Discount rate, minimum purchase amount, maximum discount
- **Validity Period**: Deal start date and end date
- **Terms and Conditions**: Deal terms and restrictions

**6.8 Special Features**
- **Auto Issue**: Deals that are automatically issued to eligible users
- **Membership Exclusive**: Deals exclusive to certain membership levels (VIP, VVIP)
- **Usage Limits**: Deal usage limits (once per month, etc.)

---

### 7. Coupons (쿠폰)
- **Path**: `/coupons` or `/my-coupons` or `/vouchers`
- **Purpose**: Display available coupons, discount information, and allow users to view and use coupons
- **Description**: Coupon listing page showing available discounts, validity periods, and usage conditions

#### Key Features:

**7.1 Coupon List Display**
- **Coupon Cards**: Display coupon information in card format
- **Coupon Information**:
  - **Name Discount**: Coupon name/description
  - **Discount Rate**: Discount percentage or amount (displayed as badge)
  - **Active Badge**: Indicates if coupon is currently active
  - **Code**: Coupon code (if applicable)
  - **Minimum Purchase Amount**: Minimum purchase required to use coupon
  - **Maximum Discount**: Maximum discount amount that can be applied
  - **Start Date**: Coupon validity start date
  - **End Date**: Coupon validity end date
  - **Issuance Target**: Target membership level or user group (e.g., VIP, VVIP)
- **Action Buttons**: View details, Use coupon, Copy code (if applicable)

**7.2 Coupon Categories/Filtering**
- **Filter by Status**: Active, Expired, Used, Available
- **Filter by Type**: Percentage discount, Fixed amount, Points
- **Filter by Membership Level**: All, Silver, Gold, VIP, VVIP
- **Search**: Search by coupon name or code

---

### 8. Product Listing / Market (상품 목록)
- **Path**: `/market` or `/products` or `/product-list`
- **Purpose**: Display comprehensive product listings with filtering and search capabilities
- **Description**: Full product catalog page with advanced filtering options, search functionality, and product grid display

#### Key Features:

**8.1 Header / Navigation**
- **Logo**: Brand logo (e.g., "Jju Jjuwangmol")
- **Navigation Menu**: Links (Main, Service Introduction, Content, This week's special price, Market)
- **Utility Icons** (Right side):
  - Search icon (magnifying glass)
  - Heart icon (favorites/wishlist)
  - Shopping cart icon
  - "Log in" text link (if not logged in)

**8.2 Left Sidebar - Filtering Panel**
- **Panel Title**: "Category" label at top
- **Category Filters**: List of checkboxes for product categories
  - "Livestock"
  - "Convenience"
  - "Fisher"
  - "Food"
  - "Side"
  - Additional categories as applicable
- **Price Range Filter**: Horizontal slider for selecting price range
  - Minimum: "0 won"
  - Maximum: "100,000 won" (or higher)
  - Users can adjust slider to set custom price range
- **Brand Filter**: List of checkboxes for different brands
  - "Jjuwang Farm"
  - "Jjuwang Foods"
  - "Jjuwang fruit"
  - "Jjuwang Health"
  - "Jjuwang Livestock"
  - "Jjuwangsusan"
  - Additional brands as applicable

**8.3 Main Content Area - Top Controls**
- **Search Bar**: Text input field with placeholder "Search for a product name or brand"
  - Located at top of main content area
  - Search icon on right side
- **Product Count**: Displays total number of products (e.g., "36 products")
  - Located below search bar
- **Sort By Dropdown**: Dropdown menu labeled "Sort by" for arranging product listings
  - Options: Latest, Popularity, Price (Low to High), Price (High to Low), Rating, etc.
  - Located on right side of top controls

**8.4 Product Grid Display**
- **Grid Layout**: Responsive grid layout displaying product cards
  - Typically 4 columns on desktop
  - Responsive breakpoints for tablet/mobile
- **Product Card Structure**:
  - **HOT Badge**: Red oval-shaped badge displayed on top-left corner of image (for special/hot products)
  - **Product Image**: Prominent product image/thumbnail
  - **Brand/Category**: Product brand or category name (e.g., "Jjuwang Farm", "Jjuwang Foods")
  - **Product Name**: Product title/description (e.g., "10kg Premium Organic Rice", "Jjuwang Premium Kimchi 1kg")
  - **Rating**: Star rating (e.g., "★4.8") followed by number of reviews in parentheses (e.g., "(124)")
  - **Price Information**:
    - Original price (strikethrough) - if discounted
    - Discount percentage badge (e.g., "22%", "20%", "18%") in red
    - Discounted price in bold (e.g., "35,000 won", "12,000 won")
    - Or single price display if no discount
- **Pagination**: Navigate through product pages (if applicable)

**8.5 Product Actions**
- **View Details**: Clicking product card navigates to product detail page
- **Add to Cart**: Add product to shopping cart (if applicable)
- **Add to Favorites**: Save product to favorites/wishlist (if applicable)

---

### 9. Product Detail (상품 상세)
- **Path**: `/product/[id]` or `/products/[id]` or `/product-detail`
- **Purpose**: Display comprehensive product information, purchase options, and customer interactions
- **Description**: Detailed product page showing product images, specifications, pricing, purchase options, reviews, and Q&A section

#### Key Features:

**9.1 Product Header**
- **Seller Name**: Seller/brand name displayed at top (e.g., "Jjuwang Farm")
- **Product Title**: Main product name (e.g., "10kg Premium Organic Rice")
- **Rating**: Star rating display with review count (e.g., "★★★★ 4.8 (124 reviews)")

**9.2 Product Visuals (Left Side)**
- **Main Product Image**: Large, prominent product image display
- **Thumbnail Images**: Smaller thumbnail images below main image
  - Users can click thumbnails to change main image
  - Multiple product images can be displayed

**9.3 Product Information & Purchase Options (Right Side)**
- **Pricing Information**:
  - **Regular Price**: Original price displayed with strikethrough (e.g., "45,000 Won")
  - **Discount Badge**: Badge indicating discount (e.g., "clista" badge showing "10,000 won discount from regular price")
  - **Special Discount Price**: Prominently displayed discounted price (e.g., "35,000 Won")
- **Delivery & Inventory**:
  - **Delivery Fee**: Display delivery fee information (e.g., "free")
  - **Inventory**: Display stock quantity (e.g., "50 left")
- **Options Selector**: Dropdown menu labeled "Select options" with placeholder "Select an option"
  - Users can select product variants/options
- **Quantity Selector**: Input field with quantity controls
  - Current quantity displayed (e.g., "1")
  - "-" button to decrease quantity
  - "+" button to increase quantity
- **Total Product Price**: Display total price based on quantity and options (e.g., "Total product price: 35,000 Won")
- **Action Buttons**:
  - **Wishlist Button**: Button with heart icon and text (e.g., "Stear" or "Heart") to add to wishlist/favorites
  - **Shopping Cart Button**: Button with shopping cart icon and text "Shopping Cart" to add to cart
  - **Purchase Button**: Orange button labeled "purchase" for direct purchase

**9.4 Product Information Tabs**
- **Tab Options**:
  - "Product Details" tab
  - "Product Reviews (X)" tab - shows review count
  - "Product Inquiry (X)" tab - shows inquiry count, can be active (highlighted with darker background and orange underline)
- **Tab Behavior**: Clicking tabs switches content below

**9.5 Product Details Tab Content**
- **Product Specifications**: Detailed product information
- **Product Description**: Full product description and features
- **Product Images**: Additional product images
- **Usage Instructions**: How to use the product (if applicable)
- **Additional Information**: Any other relevant product details

**9.6 Product Reviews Tab Content**
- **Review List**: Display customer reviews
- **Review Information**: Each review shows:
  - Rating (stars)
  - Reviewer name/ID
  - Review date
  - Review content
  - Review images (if applicable)
- **Review Statistics**: Overall rating summary
- **Write Review**: Option to write a review (if logged in)

**9.7 Product Inquiry Tab Content**
- **Filter Dropdown**: Dropdown menu (e.g., "enti" or "Entire"/"All") to filter inquiries
- **Contact Us Button**: Button to contact seller/customer service
- **Q&A Format**: Questions and answers displayed
  - **Question Display**:
    - Question text
    - Asked by: User ID/name (e.g., "anonymt")
    - Date asked (e.g., "25-10-20")
  - **Answer Display**:
    - Answer text
    - Answered by: Seller/Admin (e.g., "Seller")
    - Date answered (e.g., "2025-10-20")
  - **Status Badge**: Badge indicating status (e.g., "waiting for reply" or "replying for review" in orange)
- **Example Q&A Topics**:
  - Delivery time inquiries
  - Product size/dimensions
  - Expiration date information
  - Other product-related questions

**9.8 Bottom Action Buttons (Sticky/Fixed)**
- **Repeated Action Buttons**: Same action buttons (wishlist, shopping cart, purchase) repeated at bottom of page
  - Provides easy access when scrolling down
  - Sticky/fixed positioning (if applicable)

**9.9 Footer Section**
- **Four Column Layout**:
  - **Column 1 - Company Information**:
    - Company name (e.g., "Jjuwang")
    - Business Registration Number (e.g., "123-45-67890")
    - Order Business Registration Number (e.g., "2024-Seo")
  - **Column 2 - Customer Service Center**:
    - Phone number (e.g., "1577-1234")
    - Operating hours (e.g., "Weekdays 09:00 - 18:00")
    - Weekend/holiday information
    - Email address (e.g., "cs@juwang.com")
  - **Column 3 - Shortcut Links**:
    - "About the company"
    - "Terms of Use"
    - "privacy policy"
    - "User Guide"
  - **Column 4 - Additional Information**:
    - Address (e.g., "123 Teheran-ro, Gangnam-gu, Seoul")
    - FAX number (e.g., "02-1234-5678")
    - Personal Information Protection Officer (e.g., "Jjuwang manager")
- **Copyright**: "© 2025 [Company Name]. All rights reserved." at bottom

---

### 10. Shopping Cart (장바구니)
- **Path**: `/cart` or `/shopping-cart` or `/basket`
- **Purpose**: Display selected products, manage quantities, and proceed to checkout
- **Description**: Shopping cart page showing user's selected products with quantity controls, selection management, and order summary

#### Key Features:

**10.1 Header / Navigation**
- **Logo**: Brand logo (e.g., black square with "Jju" in white, followed by "Jjuwangmol" text)
- **Navigation Menu**: Links (Main, Service Introduction, Content, This week's special, Market)
- **Utility Icons** (Right side):
  - Search icon (magnifying glass)
  - Heart icon (favorites/wishlist)
  - Shopping cart icon
  - "Log in" text link (if not logged in)

**10.2 Main Content Area - Shopping Cart Items**
- **Page Title**: "Shopping Cart" prominently displayed at top left
- **Selection Controls**:
  - **Select All Checkbox**: Checkbox labeled "Select All" to select/deselect all products
  - **Delete Selection Link**: Text link "Delete selection" to remove selected items
- **Product List Table**:
  - **Table Headers**:
    - "Product Information" (left column)
    - "quantity" (middle column)
    - "amount" (right column)
  - **Product Row Structure**:
    - **Checkbox**: Individual checkbox for each product (checked/unchecked)
    - **Product Image**: Product thumbnail/image
    - **Product Name**: Product title (e.g., "10kg Premium Organic Rice", "Jjuwang Premium Kimchi 1kg")
    - **Option**: Product option/variant displayed (e.g., "Option: 10kg")
    - **Quantity Controls**:
      - Minus ("-") button to decrease quantity
      - Quantity display (e.g., "1", "2")
      - Plus ("+") button to increase quantity
    - **Amount**: Individual product total price (e.g., "70,000 won", "12,000 won")
    - **Delete Icon**: Trash can icon on far right to remove individual item
  - **Product Examples**:
    - Multiple products can be displayed in table format
    - Each product row shows all relevant information

**10.3 Order Summary (Right Sidebar)**
- **Section Title**: "Order amount"
- **Price Breakdown**:
  - **Product Price**: Sum of all selected products (e.g., "82,000 won")
  - **Delivery Fee**: Shipping cost (e.g., "0 won" for free delivery)
  - **Total Order Amount**: Final total displayed in bold red text (e.g., "82,000 won")
- **Action Buttons**:
  - **Order Button**: Prominent dark-colored button labeled "Order" to proceed to checkout
  - **Continue Shopping Link**: Text link "Continue shopping" below Order button to return to product listings

**10.4 Cart Functionality**
- **Quantity Update**: Users can increase/decrease quantity using +/- buttons
- **Item Selection**: Users can select/deselect individual items or all items
- **Item Removal**: Users can delete individual items or selected items
- **Price Calculation**: Total amount updates automatically based on selections and quantities
- **Empty Cart**: Display empty state message when cart is empty (if applicable)

---

### 11. Payment / Checkout (결제)
- **Path**: `/payment` or `/checkout` or `/order`
- **Purpose**: Complete order placement with delivery information and payment method selection
- **Description**: Payment/Order screen divided into two sections: left section (checkout form) and right section (payment summary)

#### Key Features:

**11.1 Header / Navigation**
- **Logo**: Brand logo (e.g., "Jjuwangmol")
- **Navigation Menu**: Links (Main, Service Introduction, Content, This week's special, Market)
- **Utility Icons** (Right side):
  - Search icon (magnifying glass)
  - Heart icon (favorites/wishlist)
  - Shopping cart icon
  - "Log in" text link (if not logged in)

**11.2 Left Section - Checkout Form (Main Content Area)**
- **Layout**: Multiple white cards, each representing a different category of information

**11.2.1 Ordered Products Card**
- **Product Display**:
  - Product image (e.g., multiple small bags of rice)
  - Product name (e.g., "10kg Premium Organic Rice")
  - Option/Variant: "Option: [variant name]" (e.g., "Option: @hti")
  - Quantity: "ty: [number]" (e.g., "ty: 2")
  - Price: Product total price displayed to the right (e.g., "70,000 won")

**11.2.2 Orderer Information Card**
- **Form Fields**:
  - **Name**: Input field labeled "name" (pre-filled with user name, e.g., "Hong Gil-dong")
  - **Email**: Input field labeled "email" (pre-filled with user email, e.g., "user@juwang.com")
  - **Phone Number**: Input field labeled "phone number" (pre-filled with user phone, e.g., "010-1234-5678")
- **Pre-filled Data**: Fields are automatically populated with logged-in user information
- **Editable**: Users can modify the information if needed

**11.2.3 Delivery Information Card**
- **Shipping Address Selection**:
  - Radio buttons for address selection
  - **Default Address Option**: "home" radio button (selected)
    - Label: "Default shipping address"
    - Address Display: "Hong Gil-dong | [phone] [building], [street address], [district], [city]"
    - Example: "Hong Gil-dong | 9123433405,6Bwang Building, 123 Teheran-ro, Gangnam-gu, Seoul"
  - **Company Address Option**: "company" radio button
    - Address Display: "Hong Gil-dong | [phone] [building], [street address], [district], [city]"
    - Example: "Hong Gil-dong | 031484ther, Jjuwang Tower, 209 Sejong-daero, Jongno-gu, Seoul"
- **Add New Address**: Text link "Add a new shipping address" below address details
  - Opens modal/form to add new shipping address

**11.2.4 Use Points Card**
- **Points Input Field**: Input field showing current points to use (default: "0")
- **Full Use Button**: Button labeled "Full use" next to input field
  - Clicking button fills input with maximum available points
- **Points Held Display**: Text showing "Points held: [amount]P" (e.g., "Points held: 5,000P")
- **Points Application**: Points are deducted from total payment amount

**11.2.5 Payment Method Card**
- **Payment Options**: List of payment methods with radio buttons
  - **Credit Card**: Radio button (selected by default)
  - **Kakao Pay**: Radio button
  - **Tospay**: Radio button
  - Additional payment methods as applicable
- **Selection**: Only one payment method can be selected at a time

**11.2.6 Agreement Checkbox**
- **Checkbox**: Checkbox with text "I have reviewed the order details and agree to payment."
- **Required**: Must be checked before payment can be completed
- **Validation**: Payment button disabled if checkbox is unchecked

**11.3 Right Section - Payment Summary**
- **Layout**: Single white card titled "Final payment amount"

**11.3.1 Price Breakdown**
- **Product Price**: Sum of all ordered products (e.g., "70,000 won")
- **Delivery Fee**: Shipping cost (e.g., "3,000 won")
- **Total Payment Amount**: Final total displayed in larger, bold font (e.g., "73,000 won")
  - Calculated as: Product Price + Delivery Fee - Points Used

**11.3.2 Action Button**
- **Make Payment Button**: Dark-colored button labeled "Make a payment" at bottom of section
  - Enabled when all required fields are filled and agreement is checked
  - Disabled if validation fails
  - Clicking button processes payment and completes order

**11.4 Payment Flow**
- **Form Validation**: All required fields must be filled before payment
- **Address Validation**: Shipping address must be selected or added
- **Payment Processing**: Payment is processed based on selected payment method
- **Order Confirmation**: After successful payment, user is redirected to order confirmation page (if applicable)
- **Error Handling**: Display error messages if payment fails

---

## Rules & Notes

### General Rules
- All forms should have validation before submission
- Error messages should display appropriate meaning
- Required fields must be filled before submission
- Button states should reflect form validity (disabled when invalid, enabled when valid)
- Changes should be saved only after successful submission

### Validation Rules

**Email Validation**
- Email field must have valid email format validation
- Email for registration must be unique (no duplicates)
- Error message should display appropriate meaning when validation fails
- Error messages: "Invalid email" (format error), "Email already exists" (duplicate error)

**Password Validation**
- Password must be minimum 8 characters
- Password must contain combination of English letters, numbers, and special characters
- Error message should display appropriate meaning when validation fails

**Phone Number Validation**
- Phone field accepts numbers only
- Phone must be exactly 11 digits
- Error message should display appropriate meaning when validation fails

**Number Field Validation**
- Number fields accept numbers only
- Error message should display appropriate meaning when validation fails

**General Validation**
- Required fields must be filled before submission
- **Required fields**: Skip validation if field has no information (empty/null)
- Error messages should show correct meaning for each validation case
- Error messages should be clear and user-friendly

### UI/UX
- Forms should have clear labels and placeholders
- Error messages should be displayed inline or near the relevant field
- Button states should provide clear visual feedback
- **Success Notifications**: Toast messages may be displayed when create/edit/delete (optional, minor feature)

### Data Format Standards

**Date Format**
- Use KR country format: `YYYY-MM-DD` or `YYYY.MM.DD`
- Examples: `2025-12-22` or `2025.12.22`
- Date pickers should follow this format

**Currency Format**
- Use KR country format: `50,000 KRW` (with thousand separators)
- Examples: `10,000 KRW`, `1,000,000 KRW`
- Currency display should include thousand separators and KRW suffix

**Phone Format**
- Use 11-digit format: `01012345678` (numbers only, no dashes or spaces)
- Display format may vary (e.g., `010-1234-5678` for display)

---

*This PRD will be updated as additional requirements are defined.*
