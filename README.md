# Wanderlust AI - Smart Travel Advisor & Itinerary Recommendation System Using Ontology

Wanderlust AI is a modern, responsive, full-stack travel advisor platform built on **Django**, **RDFLib**, **SPARQL**, and **Bootstrap 5**. It models worldwide travel destinations, tourist attractions, categories, user interests, and travel styles in an **OWL Ontology**, generating day-by-day itineraries and per-person budget calculations.

---

## 🌟 Key Features

1. **Professional Travel Advisor UI/UX**:
   - Deep ocean blue, turquoise/teal, white sky blue, and coral/orange design tokens.
   - Glassmorphism search cards, rounded cards, subtle shadows, and keyframe micro-animations.
   - Fallback SVG/CSS image rendering for missing image URLs.

2. **Worldwide Geographic Database**:
   - **Continents**: Asia, Europe, North America, South America, Africa, Oceania.
   - **Countries**: India, Japan, Thailand, Singapore, UAE, France, Italy, Switzerland, UK, USA, Australia, Egypt, Türkiye, Indonesia, Maldives, and more.
   - **Cities & Regions**: Visakhapatnam, Araku Valley, Hyderabad, Tirupati, Goa, Jaipur, Agra, Delhi, Tokyo, Kyoto, Osaka, Bangkok, Phuket, Singapore, Dubai, Abu Dhabi, Paris, Rome, Venice, Zurich, London, NYC, Cairo, Istanbul, Bali, etc.
   - **Tourist Attractions**: Authentic landmarks with entry fees, opening hours, estimated visiting duration, suitable interests, travel styles, ratings, and locations.

3. **Ontology-Based Recommendation Engine**:
   - Uses `travel.owl` RDF graph and SPARQL queries via `RDFLib`.
   - Semantic reasoning maps user interests, travel style (Solo, Family, Friends, Adventure, Cultural, Relaxation), budget tier, and duration.
   - Generates human-readable match explanations for every recommendation.

4. **Automatic Day-Wise Itinerary Generator**:
   - Multi-day trip schedules (Morning, Afternoon, Evening time slots).
   - Sensible attraction ordering based on duration and proximity.
   - Pacing options: Relaxed (1-2 places/day), Balanced (3-4 places/day), Busy (5+ places/day).
   - Includes meal breaks, transport transfers, and multi-city travel days.
   - Real-time interactive schedule modification (delete/reorder items).

5. **Group Travel & Budget Calculator**:
   - Breakdown across 6 categories: Intercity Transport/Flights, Accommodation (with room sharing math), Food & Dining, Attraction Entry Tickets, Local Transfers, Visa & Insurance.
   - Outputs: Total Group Cost, Per-Person Cost, Daily Average per Traveler, Remaining Budget vs Target.
   - Actionable money-saving suggestions and lower-cost alternatives.

6. **International Travel Guide & Visa Portal**:
   - Timezone differences, local currencies, languages, emergency travel advisories, official visa portal links, and interactive pre-departure document checklists.

---

## 🚀 Quick Start Guide

### 1. Prerequisites
- Python 3.10+
- Django 6.1+
- RDFLib 7.6+

### 2. Database Migration & Data Seeding
Run the following commands in the project directory:

```bash
# Apply database migrations
python manage.py migrate

# Seed database with worldwide countries, cities, categories, and attractions
python manage.py seed_destinations
```

### 3. Running Unit Tests
```bash
python manage.py test tests
```

### 4. Running the Local Development Server
```bash
python manage.py runserver
```

Open your browser at `http://127.0.0.1:8000/`.

---

## 🛠 Project Structure

- `destinations/`: Country, Region, City, AttractionCategory, and TouristAttraction models, views, and data seeding command.
- `itinerary/`: SavedTrip, ItineraryDay, ItineraryItem models, automatic itinerary generator (`itinerary_generator.py`), and budget calculator (`budget_planner.py`).
- `ontology/`: `travel.owl` taxonomy file, `OntologyManager` RDF graph manager, and SPARQL query engine.
- `recommendations/`: Semantic scoring and attraction ranking module (`recommender.py`).
- `users/`: UserProfile model, registration, login, profile management.
- `admin_panel/`: Administrative control panel and system dashboard.
- `static/css/main.css` & `static/js/main.js`: Design tokens and client-side interactions.
"# Travel-Recommandation-" 
