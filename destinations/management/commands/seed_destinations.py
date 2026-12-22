import os
import django
from django.core.management.base import BaseCommand
from destinations.models import Continent, Country, Region, City, AttractionCategory, TouristAttraction


class Command(BaseCommand):
    help = 'Seeds database with worldwide countries, cities, categories, and attractions'

    def handle(self, *args, **options):
        self.stdout.write("Starting destination seeding...")

        # 1. Continents
        continents_data = [
            ("Asia", "AS", "Home to diverse ancient cultures, tropical beaches, and futuristic metropolises.", "https://images.unsplash.com/photo-1535139262971-c51845709a48?q=80&w=1000"),
            ("Europe", "EU", "Rich history, iconic architecture, fairy-tale castles, and alpine scenery.", "https://images.unsplash.com/photo-1499856871958-5b9627545d1a?q=80&w=1000"),
            ("North America", "NA", "Vast landscapes, vibrant global cities, and national natural wonders.", "https://images.unsplash.com/photo-1485738422979-f5c462d49f74?q=80&w=1000"),
            ("South America", "SA", "Lush rainforests, ancient civilizations, and passionate cultural life.", "https://images.unsplash.com/photo-1483729558449-99ef09a8c325?q=80&w=1000"),
            ("Africa", "AF", "Wildlife safaris, ancient pyramids, majestic coastlines, and rich tribal heritage.", "https://images.unsplash.com/photo-1516026672322-bc52d61a55d5?q=80&w=1000"),
            ("Oceania", "OC", "Pristine ocean reefs, volcanic landscapes, and laid-back coastal cities.", "https://images.unsplash.com/photo-1506973035872-a4ec16b8e8d9?q=80&w=1000"),
        ]

        continents = {}
        for name, code, desc, img in continents_data:
            c, _ = Continent.objects.get_or_create(name=name, defaults={'code': code, 'description': desc, 'image_url': img})
            continents[name] = c

        # 2. Attraction Categories
        categories_data = [
            ("Beaches & Islands", "bi-tsunami", "Sun-soaked coastal beaches, tropical islands, and snorkeling spots."),
            ("Mountains & Viewpoints", "bi-triangle", "Alpine peaks, scenic trekking points, and panoramic mountain views."),
            ("Historical Monuments", "bi-bank", "Ancient palaces, historic forts, UNESCO heritage sites, and castles."),
            ("Museums & Art Galleries", "bi-building-columns", "Art collections, historic museums, and cultural exhibits."),
            ("Temples & Religious Sites", "bi-flower1", "Sacred temples, majestic cathedrals, and ancient shrines."),
            ("Parks & Nature", "bi-tree", "Botanical gardens, national wildlife parks, and lakes."),
            ("Adventure & Outdoors", "bi-compass", "Trekking, water sports, desert safaris, and hiking trails."),
            ("Shopping & Markets", "bi-bag-check", "Bustling night markets, luxury shopping malls, and local bazaars."),
            ("Food & Culinary", "bi-cup-hot", "Famous street food hubs, traditional dining, and food markets."),
            ("Family & Entertainment", "bi-balloon-heart", "Theme parks, aquariums, zoos, and family-friendly entertainment."),
        ]

        categories = {}
        for name, icon, desc in categories_data:
            cat, _ = AttractionCategory.objects.get_or_create(name=name, defaults={'icon': icon, 'description': desc})
            categories[name] = cat

        # 3. Countries Data
        countries_info = [
            ("India", "Asia", "IND", "🇮🇳", "INR", "₹", "Hindi / English", "IST (UTC+5:30)", "https://indianvisaonline.gov.in", "Visakhapatnam, Goa, Delhi, Jaipur, Kerala, Taj Mahal", "https://images.unsplash.com/photo-1524492412937-b28074a5d7da?q=80&w=1000", True),
            ("Japan", "Asia", "JPN", "🇯🇵", "JPY", "¥", "Japanese", "JST (UTC+9)", "https://www.mofa.go.jp", "Land of the rising sun, ancient temples, Mount Fuji, and Tokyo", "https://images.unsplash.com/photo-1493976040374-85c8e12f0c0e?q=80&w=1000", True),
            ("Thailand", "Asia", "THA", "🇹🇭", "THB", "฿", "Thai", "ICT (UTC+7)", "https://consular.mfa.go.th", "Tropical beaches, royal palaces, ornate temples, and night markets", "https://images.unsplash.com/photo-1508009603885-50cf7c579365?q=80&w=1000", True),
            ("Singapore", "Asia", "SGP", "🇸🇬", "SGD", "S$", "English / Malay", "SGT (UTC+8)", "https://www.ica.gov.sg", "Futuristic garden city, iconic skyline, and cultural food hubs", "https://images.unsplash.com/photo-1525625293386-3f8f99389edd?q=80&w=1000", True),
            ("United Arab Emirates", "Asia", "ARE", "🇦🇪", "AED", "🇦🇪", "Arabic / English", "GST (UTC+4)", "https://u.ae/en/information-and-services/visa-and-emirates-id", "Luxury shopping, ultra-modern architecture, and desert safaris", "https://images.unsplash.com/photo-1512453979798-5ea266f8880c?q=80&w=1000", True),
            ("France", "Europe", "FRA", "🇫🇷", "EUR", "€", "French", "CET (UTC+1)", "https://france-visas.gouv.fr", "Romance in Paris, French Riviera beaches, and gourmet culinary arts", "https://images.unsplash.com/photo-1502602898657-3e91760cbb34?q=80&w=1000", True),
            ("Italy", "Europe", "ITA", "🇮🇹", "EUR", "€", "Italian", "CET (UTC+1)", "https://vistoperitalia.esteri.it", "Ancient Roman ruins, Venetian canals, Tuscan countryside, and cuisine", "https://images.unsplash.com/photo-1552832230-c0197dd311b5?q=80&w=1000", True),
            ("Switzerland", "Europe", "CHE", "🇨🇭", "CHF", "CHF", "German / French", "CET (UTC+1)", "https://www.sem.admin.ch", "Majestic Swiss Alps, pristine lakes, luxury watches, and chocolate", "https://images.unsplash.com/photo-1530122037265-a5f1f91d3b99?q=80&w=1000", True),
            ("United Kingdom", "Europe", "GBR", "🇬🇧", "GBP", "£", "English", "GMT (UTC+0)", "https://www.gov.uk/browse/visas-immigration", "Historic London landmarks, Scottish Highlands, and rich heritage", "https://images.unsplash.com/photo-1513635269975-59663e0ac1ad?q=80&w=1000", True),
            ("United States", "North America", "USA", "🇺🇸", "USD", "$", "English", "EST / PST", "https://travel.state.gov", "Iconic cities from New York to California, and vast national parks", "https://images.unsplash.com/photo-1496442226666-8d4d0e62e6e9?q=80&w=1000", True),
            ("Australia", "Oceania", "AUS", "🇦🇺", "AUD", "A$", "English", "AEST (UTC+10)", "https://immi.homeaffairs.gov.au", "Sydney Opera House, Great Barrier Reef, and unique wildlife", "https://images.unsplash.com/photo-1523482580672-f109ba8cb9be?q=80&w=1000", True),
            ("Egypt", "Africa", "EGY", "🇪🇬", "EGP", "E£", "Arabic", "EEST (UTC+3)", "https://visa2egypt.gov.eg", "Great Pyramids of Giza, the Nile River, and ancient Pharaoh treasures", "https://images.unsplash.com/photo-1503177119275-0aa32b3a9368?q=80&w=1000", True),
            ("Türkiye", "Asia", "TUR", "🇹🇷", "TRY", "₺", "Turkish", "TRT (UTC+3)", "https://www.evisa.gov.tr", "Where East meets West: Istanbul, hot air balloons in Cappadocia", "https://images.unsplash.com/photo-1524231757912-21f4fe3a7200?q=80&w=1000", True),
            ("Indonesia", "Asia", "IDN", "🇮🇩", "IDR", "Rp", "Indonesian", "WITA (UTC+8)", "https://evisa.imigrasi.go.id", "Bali beaches, lush terraced rice fields, and spiritual temples", "https://images.unsplash.com/photo-1537996194471-e657df975ab4?q=80&w=1000", True),
            ("Maldives", "Asia", "MDV", "🇲🇻", "MVR", "Rf", "Dhivehi / English", "MVT (UTC+5)", "https://immigration.gov.mv", "Overwater luxury bungalows, crystal white sand, and vibrant corals", "https://images.unsplash.com/photo-1514282401047-d79a71a590e8?q=80&w=1000", True),
        ]

        countries = {}
        for cname, cont_name, code, flag, curr, symbol, lang, tz, visa, desc, img, pop in countries_info:
            country, _ = Country.objects.get_or_create(
                name=cname,
                defaults={
                    'continent': continents[cont_name],
                    'code': code,
                    'flag_icon': flag,
                    'currency': curr,
                    'currency_symbol': symbol,
                    'language': lang,
                    'timezone': tz,
                    'visa_info_url': visa,
                    'description': desc,
                    'cover_image': img,
                    'is_popular': pop
                }
            )
            countries[cname] = country

        # 4. Cities Data
        cities_info = [
            # India
            ("Visakhapatnam", "India", "Port city with scenic coastal beaches, Submarine Museum, and Eastern Ghats views.", "https://images.unsplash.com/photo-1620766182966-c6eb5ed2b788?q=80&w=1000", 45.0, True),
            ("Araku Valley", "India", "Lush hill station famous for coffee plantations, Borra Caves, and tribal heritage.", "https://images.unsplash.com/photo-1596402184320-417e7178b2cd?q=80&w=1000", 35.0, True),
            ("Hyderabad", "India", "City of Pearls, Charminar, Golconda Fort, and world-famous Hyderabadi Biryani.", "https://images.unsplash.com/photo-1605379399642-870262d3d051?q=80&w=1000", 50.0, True),
            ("Tirupati", "India", "World-renowned sacred pilgrimage town home to Sri Venkateswara Swamy Temple.", "https://images.unsplash.com/photo-1582510003544-4d00b7f74220?q=80&w=1000", 40.0, True),
            ("Goa", "India", "India's beach paradise, famous for golden sands, Portuguese architecture, and nightlife.", "https://images.unsplash.com/photo-1512343879784-a960bf40e7f2?q=80&w=1000", 60.0, True),
            ("Jaipur", "India", "The Pink City, magnificent Amber Fort, Hawa Mahal, and royal Rajasthani culture.", "https://images.unsplash.com/photo-1477587458883-47145ed94245?q=80&w=1000", 55.0, True),
            ("Agra", "India", "Home of the iconic Taj Mahal, Agra Fort, and rich Mughal history.", "https://images.unsplash.com/photo-1564507592333-c60657eea523?q=80&w=1000", 50.0, True),
            ("Delhi", "India", "India's historic capital blending ancient monuments like Qutub Minar with bustling markets.", "https://images.unsplash.com/photo-1587474260584-136574528ed5?q=80&w=1000", 55.0, True),
            ("Kochi", "India", "Queen of the Arabian Sea, Chinese fishing nets, Fort Kochi heritage, and backwaters.", "https://images.unsplash.com/photo-1602216056096-3b40cc0c9944?q=80&w=1000", 45.0, True),
            ("Munnar", "India", "Breathtaking tea plantations, mist-covered hills, and rare flora and fauna.", "https://images.unsplash.com/photo-1593693397690-362cb9666fc2?q=80&w=1000", 45.0, True),

            # Japan
            ("Tokyo", "Japan", "Ultra-modern capital featuring Shibuya Crossing, historic Senso-ji, and anime culture.", "https://images.unsplash.com/photo-1503899036084-c55cdd92da26?q=80&w=1000", 120.0, True),
            ("Kyoto", "Japan", "Cultural heart of Japan with thousands of classical Buddhist temples, gardens, and geishas.", "https://images.unsplash.com/photo-1493976040374-85c8e12f0c0e?q=80&w=1000", 100.0, True),
            ("Osaka", "Japan", "Japan's food capital famous for Dotonbori street food, Osaka Castle, and nightlife.", "https://images.unsplash.com/photo-1590559899731-a382839e5549?q=80&w=1000", 95.0, True),

            # Thailand
            ("Bangkok", "Japan", "Bustling capital known for ornate shrines, Grand Palace, and floating markets.", "https://images.unsplash.com/photo-1508009603885-50cf7c579365?q=80&w=1000", 60.0, True),
            ("Phuket", "Thailand", "Thailand's largest island featuring Patong beach, Phi Phi island tours, and nightlife.", "https://images.unsplash.com/photo-1589394815804-964ed0be2eb5?q=80&w=1000", 70.0, True),

            # Singapore
            ("Singapore City", "Singapore", "Gardens by the Bay, Marina Bay Sands, Sentosa Island, and Jewel Changi.", "https://images.unsplash.com/photo-1525625293386-3f8f99389edd?q=80&w=1000", 130.0, True),

            # UAE
            ("Dubai", "United Arab Emirates", "Burj Khalifa, Palm Jumeirah, Dubai Mall, and luxury desert safaris.", "https://images.unsplash.com/photo-1512453979798-5ea266f8880c?q=80&w=1000", 160.0, True),
            ("Abu Dhabi", "United Arab Emirates", "Sheikh Zayed Grand Mosque, Louvre Abu Dhabi, and Yas Island.", "https://images.unsplash.com/photo-1512632578888-169bbbc64f33?q=80&w=1000", 140.0, True),

            # France
            ("Paris", "France", "The City of Light: Eiffel Tower, Louvre Museum, Notre-Dame, and Seine cruises.", "https://images.unsplash.com/photo-1502602898657-3e91760cbb34?q=80&w=1000", 140.0, True),

            # Italy
            ("Rome", "Italy", "The Eternal City: Colosseum, Vatican City, Trevi Fountain, and Roman Forum.", "https://images.unsplash.com/photo-1552832230-c0197dd311b5?q=80&w=1000", 125.0, True),
            ("Venice", "Italy", "Romantic canal city with Grand Canal gondolas, St. Mark's Basilica, and Rialto Bridge.", "https://images.unsplash.com/photo-1514890547357-a9ee288728e0?q=80&w=1000", 135.0, True),

            # Switzerland
            ("Zurich", "Switzerland", "Lakeside financial hub with charming Old Town, Bahnhofstrasse, and Alpine views.", "https://images.unsplash.com/photo-1515488042361-ee00e0ddd4e4?q=80&w=1000", 180.0, True),

            # UK
            ("London", "United Kingdom", "Big Ben, Tower Bridge, British Museum, Buckingham Palace, and West End.", "https://images.unsplash.com/photo-1513635269975-59663e0ac1ad?q=80&w=1000", 150.0, True),

            # USA
            ("New York City", "United States", "Times Square, Statue of Liberty, Central Park, and Empire State Building.", "https://images.unsplash.com/photo-1496442226666-8d4d0e62e6e9?q=80&w=1000", 180.0, True),

            # Egypt
            ("Cairo", "Egypt", "Great Pyramids of Giza, the Sphinx, and Grand Egyptian Museum.", "https://images.unsplash.com/photo-1503177119275-0aa32b3a9368?q=80&w=1000", 55.0, True),

            # Türkiye
            ("Istanbul", "Türkiye", "Hagia Sophia, Blue Mosque, Grand Bazaar, and Bosphorus Strait cruise.", "https://images.unsplash.com/photo-1524231757912-21f4fe3a7200?q=80&w=1000", 75.0, True),
        ]

        cities = {}
        for cname, country_name, desc, img, budget, pop in cities_info:
            country_obj = countries.get(country_name)
            if country_obj:
                c, _ = City.objects.get_or_create(
                    name=cname,
                    country=country_obj,
                    defaults={
                        'description': desc,
                        'image_url': img,
                        'cover_image': img,
                        'avg_daily_budget': budget,
                        'is_popular': pop
                    }
                )
                cities[cname] = c

        # 5. Tourist Attractions Data (Detailed authentic records)
        attractions_seed = [
            # Visakhapatnam
            ("Rishi Konda Beach", "Visakhapatnam", "Beaches & Islands", "Golden sand beach with pristine waves, water sports, and sunset views.", "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?q=80&w=1000", 3.0, "06:00 AM - 07:00 PM", 0.0, ["Beaches", "Nature", "Relaxation"], ["Solo", "Family", "Friends"], 4.7),
            ("INS Kursura Submarine Museum", "Visakhapatnam", "Museums & Art Galleries", "Real decommissioned Soviet-built submarine converted into a museum on RK Beach.", "https://images.unsplash.com/photo-1544551763-46a013bb70d5?q=80&w=1000", 1.5, "02:00 PM - 08:30 PM", 5.0, ["History", "Culture", "Educational"], ["Family", "Friends"], 4.8),
            ("Kailasagiri Hill Park", "Visakhapatnam", "Parks & Nature", "Hilltop park offering panoramic views of the Bay of Bengal, ropeway rides, and giant Shiva-Parvathi statue.", "https://images.unsplash.com/photo-1506744038136-46273834b3fb?q=80&w=1000", 2.5, "06:00 AM - 08:00 PM", 2.0, ["Nature", "Photography", "Family"], ["Family", "Relaxation"], 4.6),
            ("Dolphin's Nose & Lighthouse", "Visakhapatnam", "Mountains & Viewpoints", "Natural rocky promontory shaped like a dolphin's nose with a powerful lighthouse.", "https://images.unsplash.com/photo-1519046904884-53103b34b206?q=80&w=1000", 2.0, "03:00 PM - 05:00 PM", 1.0, ["Photography", "Nature"], ["Solo", "Friends"], 4.5),

            # Araku Valley
            ("Borra Caves", "Araku Valley", "Parks & Nature", "Million-year-old limestone caves featuring majestic stalactite and stalagmite formations.", "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?q=80&w=1000", 2.5, "10:00 AM - 05:00 PM", 4.0, ["Adventure", "Nature", "History"], ["Family", "Friends"], 4.8),
            ("Araku Coffee Plantations", "Araku Valley", "Food & Culinary", "Organic coffee gardens producing famous Araku tribal coffee.", "https://images.unsplash.com/photo-1501339847302-ac426a4a7cbb?q=80&w=1000", 2.0, "09:00 AM - 06:00 PM", 0.0, ["Food", "Nature", "Relaxation"], ["Solo", "Family"], 4.6),

            # Hyderabad
            ("Charminar", "Hyderabad", "Historical Monuments", "Iconic 16th-century mosque with four grand minarets surrounded by Laad Bazaar.", "https://images.unsplash.com/photo-1605379399642-870262d3d051?q=80&w=1000", 2.0, "09:30 AM - 05:30 PM", 1.0, ["History", "Culture", "Shopping"], ["Family", "Solo"], 4.8),
            ("Golconda Fort", "Hyderabad", "Historical Monuments", "Massive medieval fortress renowned for acoustic architecture and Koh-i-Noor history.", "https://images.unsplash.com/photo-1589308078059-be1415eab4c3?q=80&w=1000", 3.0, "09:00 AM - 05:30 PM", 3.0, ["History", "Culture", "Photography"], ["Family", "Friends"], 4.7),

            # Tokyo
            ("Senso-ji Temple", "Tokyo", "Temples & Religious Sites", "Tokyo's oldest and most famous Buddhist temple located in historic Asakusa.", "https://images.unsplash.com/photo-1503899036084-c55cdd92da26?q=80&w=1000", 2.0, "06:00 AM - 05:00 PM", 0.0, ["Culture", "History", "Photography"], ["Solo", "Family"], 4.9),
            ("Shibuya Crossing & Hachiko Statue", "Tokyo", "Shopping & Markets", "The world's busiest pedestrian intersection illuminated by giant neon screens.", "https://images.unsplash.com/photo-1542051841857-5f90071e7989?q=80&w=1000", 1.5, "Open 24 Hours", 0.0, ["Culture", "Photography", "Shopping"], ["Friends", "Solo"], 4.8),

            # Paris
            ("Eiffel Tower", "Paris", "Historical Monuments", "World-famous iron lattice tower on the Champ de Mars offering breathtaking Paris views.", "https://images.unsplash.com/photo-1502602898657-3e91760cbb34?q=80&w=1000", 3.0, "09:30 AM - 11:45 PM", 28.0, ["History", "Photography", "Culture"], ["Family", "Solo", "Friends"], 4.9),
            ("Louvre Museum", "Paris", "Museums & Art Galleries", "World's largest art museum housing the Mona Lisa and Venus de Milo.", "https://images.unsplash.com/photo-1499856871958-5b9627545d1a?q=80&w=1000", 4.0, "09:00 AM - 06:00 PM", 22.0, ["Culture", "History", "Educational"], ["Family", "Solo"], 4.9),

            # Dubai
            ("Burj Khalifa", "Dubai", "Historical Monuments", "The world's tallest building featuring 148th floor observation decks.", "https://images.unsplash.com/photo-1512453979798-5ea266f8880c?q=80&w=1000", 2.5, "08:30 AM - 11:00 PM", 45.0, ["Photography", "Family", "Shopping"], ["Family", "Friends"], 4.9),
            ("Dubai Desert Safari", "Dubai", "Adventure & Outdoors", "Thrilling dune bashing, camel riding, falconry, and Bedouin dinner under the stars.", "https://images.unsplash.com/photo-1451187580459-43490279c0fa?q=80&w=1000", 6.0, "03:00 PM - 09:00 PM", 70.0, ["Adventure", "Nature", "Food"], ["Family", "Friends"], 4.8),

            # Rome
            ("Colosseum & Roman Forum", "Rome", "Historical Monuments", "Ancient Roman amphitheater where gladiators fought in imperial Rome.", "https://images.unsplash.com/photo-1552832230-c0197dd311b5?q=80&w=1000", 3.5, "08:30 AM - 07:00 PM", 18.0, ["History", "Culture", "Educational"], ["Family", "Solo"], 4.9),
        ]

        count = 0
        for name, city_name, cat_name, desc, img, duration, hours, fee, interests_list, styles_list, rating in attractions_seed:
            city_obj = cities.get(city_name)
            cat_obj = categories.get(cat_name)
            if city_obj and cat_obj:
                TouristAttraction.objects.get_or_create(
                    name=name,
                    city=city_obj,
                    defaults={
                        'category': cat_obj,
                        'description': desc,
                        'image_url': img,
                        'estimated_duration_hours': duration,
                        'opening_hours': hours,
                        'entry_fee': fee,
                        'currency': city_obj.country.currency,
                        'suitable_interests': interests_list,
                        'travel_styles': styles_list,
                        'rating': rating,
                        'budget_category': 'Free' if fee == 0 else ('Budget' if fee < 20 else 'Moderate')
                    }
                )
                count += 1

        self.stdout.write(self.style.SUCCESS(f"Successfully seeded {len(continents)} continents, {len(countries)} countries, {len(cities)} cities, and {count} attractions!"))
