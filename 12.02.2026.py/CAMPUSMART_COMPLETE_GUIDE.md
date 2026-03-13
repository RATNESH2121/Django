# 🎓 CampusMart - Complete Development Guide

## 📋 Table of Contents
1. [Tech Stack & Architecture](#tech-stack)
2. [Project Setup](#project-setup)
3. [Database Design](#database-design)
4. [Backend Development](#backend-development)
5. [Frontend Development](#frontend-development)
6. [Integration & Testing](#integration)
7. [Deployment](#deployment)

---

## 🛠 Tech Stack (Optimized for College Project)

### Backend
- **Django 5.0** - Main framework
- **Django REST Framework** - API development
- **PostgreSQL** - Database (better than MySQL for Django)
- **JWT** - Authentication
- **Cloudinary** - Image hosting (free tier)
- **Django CORS Headers** - Cross-origin requests

### Frontend
- **React 18** - UI library
- **React Router v6** - Navigation
- **Axios** - API calls
- **TailwindCSS** - Styling (faster than custom CSS)
- **React Hook Form** - Form handling
- **React Query** - Server state management

### DevOps
- **Git/GitHub** - Version control
- **Render/Railway** - Backend hosting (free tier)
- **Vercel/Netlify** - Frontend hosting (free tier)

---

## 🚀 Phase-by-Phase Development Plan

### **PHASE 1: Environment Setup (Day 1-2)**
### **PHASE 2: Backend Core (Day 3-7)**
### **PHASE 3: Frontend Core (Day 8-12)**
### **PHASE 4: Integration (Day 13-15)**
### **PHASE 5: Polish & Deploy (Day 16-20)**

---

## 📁 Project Structure

```
campusmart/
├── backend/                 # Django project
│   ├── campusmart/         # Project settings
│   ├── users/              # User authentication
│   ├── listings/           # Product listings
│   ├── categories/         # Product categories
│   ├── media/              # Uploaded images
│   ├── requirements.txt
│   └── manage.py
│
└── frontend/               # React project
    ├── public/
    ├── src/
    │   ├── components/     # Reusable components
    │   ├── pages/          # Route pages
    │   ├── services/       # API calls
    │   ├── context/        # Auth context
    │   ├── utils/          # Helper functions
    │   └── App.jsx
    ├── package.json
    └── tailwind.config.js
```

---

## 💾 Database Schema

### Users Table
```
- id (PK)
- email (unique, college email)
- password (hashed)
- full_name
- phone_number
- hostel_name
- room_number
- department
- year (1-4)
- profile_picture (optional)
- is_verified (boolean)
- reputation_score (default 0)
- created_at
- updated_at
```

### Categories Table
```
- id (PK)
- name (Books, Electronics, Fashion, Hostel Essentials, etc.)
- icon
- created_at
```

### Listings Table
```
- id (PK)
- seller_id (FK -> Users)
- category_id (FK -> Categories)
- title
- description
- price
- original_price (optional)
- condition (New, Like New, Good, Fair)
- images (JSONField or separate table)
- is_sold (boolean, default False)
- is_urgent (boolean)
- available_until (date, optional)
- views_count
- created_at
- updated_at
```

### SavedListings Table (Wishlist)
```
- id (PK)
- user_id (FK -> Users)
- listing_id (FK -> Listings)
- created_at
```

---

## 🔐 Authentication Flow

1. User registers with college email
2. Backend sends verification email (optional for MVP)
3. User logs in → receives JWT token
4. Frontend stores token in localStorage
5. All API requests include token in headers

---

## 🎯 API Endpoints Design

### Authentication
```
POST   /api/auth/register/          # Register new user
POST   /api/auth/login/             # Login
POST   /api/auth/refresh/           # Refresh JWT token
GET    /api/auth/profile/           # Get user profile
PUT    /api/auth/profile/           # Update profile
```

### Listings
```
GET    /api/listings/               # Get all listings (with filters)
GET    /api/listings/{id}/          # Get single listing
POST   /api/listings/               # Create new listing
PUT    /api/listings/{id}/          # Update listing
DELETE /api/listings/{id}/          # Delete listing
PATCH  /api/listings/{id}/sold/     # Mark as sold
GET    /api/listings/my-listings/   # Get user's listings
```

### Categories
```
GET    /api/categories/             # Get all categories
```

### Saved Listings
```
GET    /api/saved/                  # Get user's saved listings
POST   /api/saved/{listing_id}/    # Save a listing
DELETE /api/saved/{listing_id}/    # Remove saved listing
```

### Search & Filter
```
GET    /api/listings/?search=laptop
GET    /api/listings/?category=1
GET    /api/listings/?min_price=500&max_price=2000
GET    /api/listings/?condition=Good
GET    /api/listings/?is_urgent=true
```

---

## 🎨 Frontend Pages Structure

1. **Landing Page** (`/`)
   - Hero section
   - Featured listings
   - How it works
   - CTA to register

2. **Register/Login** (`/register`, `/login`)
   - Form validation
   - Error handling

3. **Home/Browse** (`/browse`)
   - Search bar
   - Category filter
   - Sort options
   - Listing grid

4. **Listing Detail** (`/listing/:id`)
   - Image gallery
   - Seller info
   - WhatsApp contact button
   - Save/Unsave button

5. **Create Listing** (`/create`)
   - Multi-step form
   - Image upload
   - Category selection

6. **My Listings** (`/my-listings`)
   - Edit/Delete options
   - Mark as sold

7. **Saved Listings** (`/saved`)
   - Wishlist view

8. **Profile** (`/profile`)
   - View/edit profile
   - Reputation score
   - Transaction history

---

## 🔥 Key Features Implementation Notes

### Image Upload
- Use Cloudinary for image hosting
- Max 4 images per listing
- Compress on frontend before upload
- Show upload progress

### Search & Filter
- Debounced search input (500ms delay)
- URL-based filters (shareable links)
- "Clear filters" button

### Trust Indicators
- Show "Member since [date]"
- Display "X items sold"
- Hostel/Department badge
- Response time indicator (future)

### Urgency Tags
- "Available till [date]" banner
- "Leaving campus soon" badge
- Countdown timer for urgent items

### Responsive Design
- Mobile-first approach
- Touch-friendly UI
- Fast loading (< 3 seconds)

---

## 📊 Performance Optimizations

### Backend
- Database indexing on frequently queried fields
- Pagination (20 items per page)
- Image compression before saving
- Caching for categories

### Frontend
- Lazy loading images
- Code splitting by route
- Optimistic UI updates
- Skeleton loaders

---

## 🧪 Testing Checklist

### Backend
- [ ] User registration works
- [ ] JWT authentication works
- [ ] Image upload works
- [ ] Listing CRUD operations work
- [ ] Search/filter returns correct results
- [ ] Only seller can edit/delete their listings

### Frontend
- [ ] Protected routes redirect to login
- [ ] Forms validate input
- [ ] API errors show user-friendly messages
- [ ] Images load and display correctly
- [ ] Mobile responsive on all pages

---

## 🚀 Deployment Strategy

### Backend (Render/Railway)
1. Push code to GitHub
2. Create PostgreSQL database
3. Set environment variables
4. Deploy Django app
5. Run migrations
6. Create superuser

### Frontend (Vercel/Netlify)
1. Build React app
2. Set API URL environment variable
3. Deploy
4. Test production build

---

## 📈 Future Enhancements (Post-MVP)

1. In-app chat system
2. Rating/review system
3. Email notifications
4. Social auth (Google)
5. Price drop alerts
6. Similar items recommendation
7. Admin dashboard
8. Analytics tracking

---

## 🎓 College Project Tips

### For Best Marks:
1. **Documentation**: Create detailed README with screenshots
2. **Clean Code**: Follow PEP 8 (Python) and Airbnb style (JS)
3. **Git History**: Commit regularly with meaningful messages
4. **Demo Video**: Record 5-minute walkthrough
5. **Test Data**: Seed database with realistic listings
6. **Error Handling**: Show proper error messages, not crashes
7. **Responsive**: Must work on mobile

### Presentation Points:
- Problem statement (2 min)
- Tech stack justification (2 min)
- Live demo (5 min)
- Database schema explanation (2 min)
- Future scope (1 min)

---

## 📝 Next Steps

1. Read through this entire guide
2. Follow PHASE_1_SETUP.md for environment setup
3. Follow PHASE_2_BACKEND.md for backend development
4. Follow PHASE_3_FRONTEND.md for frontend development
5. Use the provided code templates

Let's start building! 🚀
