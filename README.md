# 🌿 Planteer — Plant Discovery & Management Website

### 🌱 LAB-ORM-PLANTEER

**Planteer** is a Django-based web application designed to help users explore, discover, and manage different types of plants.

The website provides detailed information about plants, including their categories, countries, benefits, and tags.

Users can search for plants, filter them by different properties, explore related plants, and share their thoughts through comments.

The project demonstrates Django ORM, database relationships, CRUD operations, template inheritance, and responsive web design.

---

## ✨ Features

### 🏠 1. Home Page
**Path:** `/`

- Modern and responsive homepage.
- Attractive hero section.
- Plant search functionality.
- Easy navigation between pages.
- Clean and user-friendly interface.

### 🌿 2. All Plants Page
**Path:** `/plants/all/`

- Display all available plants.
- Show plant images and basic information.
- Filter plants by category.
- Filter plants by edible status.
- Explore plants from different categories.

### 🌸 3. Plant Details Page
**Path:** `/plants/<plant_id>/detail/`

Displays detailed information about each plant, including:

- 🌱 Plant name
- 📝 Plant description
- 🖼️ Plant image
- 🌿 Plant category
- 🍃 Edible status
- 🌍 Countries
- 🏷️ Tags
- 💬 User comments
- 🔗 Related plants

Related plants are displayed based on their category using Django ORM filtering.

### ➕ 4. Add New Plant
**Path:** `/plants/new/`

- Add new plants to the database.
- Enter plant information.
- Select plant categories.
- Assign countries and tags.
- Add plant images.

### ✏️ 5. Update Plant
**Path:** `/plants/<plant_id>/update/`

- Edit existing plant information.
- Update descriptions and categories.
- Modify countries and tags.
- Save changes to the database.

### 🗑️ 6. Delete Plant
**Path:** `/plants/<plant_id>/delete/`

- Delete existing plants.
- Manage plant records.
- Keep the database organized.

### 🔎 7. Search Plants
**Path:** `/plants/search/`

- Search plants by name.
- Display matching results.
- Navigate directly to plant details.

### 📩 8. Contact Us
**Path:** `/contact/`

- Contact form for visitors.
- Submit messages through the website.
- Store messages in the database.

### 📬 9. Contact Messages
**Path:** `/contact/messages/`

- Display submitted contact messages.
- View visitor information and message content.

---

## 🌍 Countries & 🏷️ Tags

Planteer supports additional information to improve plant discovery and organization.

### 🌍 Countries

Plants can be associated with countries to represent their geographical distribution.

**Examples:**
- 🇸🇦 Saudi Arabia
- 🇪🇬 Egypt
- 🇮🇳 India
- 🇨🇳 China
- 🇯🇵 Japan
- 🇺🇸 United States

### 🏷️ Plant Tags

Tags help describe plant characteristics and make plant information easier to understand.

**Examples:**

`Medicinal` `Edible` `Indoor` `Outdoor` `Flowering` `Ornamental` `Aromatic` `Succulent` `Evergreen` `Herb`

A plant can have multiple tags.

---

## 💬 Plant Comments

Visitors can add comments to individual plants.

Each comment contains:

| Field | Description |
|---|---|
| Plant | Related plant |
| Full Name | Visitor's name |
| Content | Comment text |
| Created At | Comment creation date |

Comments are connected to plants using a Django ORM relationship.

---

## 🗃️ Database & Django ORM

The project uses Django ORM to manage database records and relationships.

### Main Models

- 🌱 **Plant** — Stores plant information.
- 🌿 **Category** — Organizes plants into categories.
- 🌍 **Country** — Stores countries associated with plants.
- 🏷️ **Tag** — Describes plant characteristics.
- 💬 **Comment** — Stores comments related to plants.
- 📩 **Contact** — Stores visitor messages.

### ORM Concepts

- Models and migrations
- Database queries
- Filtering
- CRUD operations
- ForeignKey relationships
- ManyToMany relationships
- Related objects

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| 🐍 Python | Backend programming |
| 🌐 Django | Web framework |
| 🗃️ Django ORM | Database operations |
| 🧱 HTML5 | Website structure |
| 🎨 CSS3 | Website styling |
| ⚡ JavaScript | Interactive functionality |
| 🎯 Bootstrap | Responsive design |
| 🗄️ SQLite | Database |

---

## 📱 Responsive Design

Planteer is designed to provide a smooth experience across different screen sizes.

- 💻 Desktop
- 📱 Mobile
- 📲 Tablet

The website includes responsive layouts, plant cards, navigation elements, and forms.

---

## 📂 Project Structure

The project is organized into multiple Django applications.

```text
Planteer/
│
├── main/
│   ├── templates/
│   ├── views.py
│   ├── urls.py
│   └── models.py
│
├── plants/
│   ├── templates/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── forms.py
│   └── admin.py
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── templates/
│
├── manage.py
│
└── README.md
```

---

## 🚀 Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone <repository-url>
```

### 2️⃣ Navigate to the Project

```bash
cd Planteer
```

### 3️⃣ Install Django

```bash
pip install django
```

### 4️⃣ Apply Database Migrations

```bash
python manage.py migrate
```

### 5️⃣ Run the Development Server

```bash
python manage.py runserver
```

### 6️⃣ Open the Website

```text
http://127.0.0.1:8000/
```

---

## 🧩 Django Concepts Applied

This project demonstrates practical knowledge of:

✅ Django Models  
✅ Django ORM  
✅ CRUD Operations  
✅ Django Forms  
✅ URL Routing  
✅ Template Inheritance  
✅ Database Relationships  
✅ Search and Filtering  
✅ Django Admin  
✅ Static Files  
✅ Responsive Web Design  

---

## 🖼️ Project Wireframes

### 🏠 Main Pages

![Main Pages Wireframe](assets/main-wireframe.png)

### 📩 Contact Pages

![Contact Pages Wireframe](assets/contact-wireframe.png)

### 🗃️ Database UML

![Database UML](assets/uml.png)

---

## 🎯 Project Objectives

The main objectives of Planteer are to:

- Build a complete Django web application.
- Practice database management using Django ORM.
- Implement CRUD operations.
- Apply database relationships.
- Create a responsive and modern user interface.
- Organize plants using categories, countries, and tags.
- Improve the user experience through search, filtering, and related plant suggestions.

---

## 🌱 Conclusion

**Planteer** combines plant discovery with practical Django web development.

The project demonstrates how Django ORM can be used to manage plants, categories, countries, tags, comments, and contact messages through an organized and responsive website.

### 🌿 Grow Your Knowledge of Nature.