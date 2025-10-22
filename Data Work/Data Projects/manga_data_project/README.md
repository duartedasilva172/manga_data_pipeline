# 📚 Manga Data ETL Project

This project demonstrates a complete ETL (Extract, Transform, Load) pipeline using Python and SQLite.  
It extracts manga data from a CSV file, transforms and cleans the data using `pandas`, and loads it into a normalized SQLite database.

## 🗂️ Project Structure

- `data/` – Contains the original CSV file (`manga.csv`)
- `db/` – Stores the SQLite database (`manga.db`)
- `etl/` – ETL scripts to load and normalize:
  - `load_manga.py`
  - `load_genres.py`
  - `load_authors.py`
- `queries/` – Placeholder for future SQL queries and analysis
- `notebooks/` – Placeholder for Jupyter notebooks (e.g., EDA or prototyping)
- `streamlit_app/` – Placeholder for a future interactive dashboard (`app.py`)

## ⚙️ How to Run

Make sure you have Python 3.9+ and `pandas` installed.

1. Clone the repo
2. Run the scripts in this order:

```bash
python etl/load_manga.py
python etl/load_genres.py
python etl/load_authors.py

---

### 💾 4. **Tools Used**

Show what tech you're using:

```markdown
## 🧰 Tools Used

- Python 3.9
- Pandas
- SQLite
- VS Code
- macOS (Local Environment)

Planned:
- Streamlit (for dashboard)

## 📈 What I Practiced

- File and folder structuring for data projects
- ETL scripting with Python
- Data cleaning and transformation using pandas
- Normalizing data (1NF) into separate relational tables
- Working with `ast.literal_eval()` and `json_normalize`
- Writing clean and readable code
- Preparing data for future analysis and visualization

## 👨‍💻 Author

**Duarte Da Silva**  
📧 [your-email@example.com]  
🔗 [LinkedIn Profile](https://www.linkedin.com/in/duartedasilvarojas/)  

