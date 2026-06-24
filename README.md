# 👷‍♂️ Labour Management System (Django + MySQL)

A complete Backend Architecture and API for managing laborers, clients, jobs, bids, and contracts.

## 🚀 Features
* **12 Fully Relational MySQL Tables:** Handled entirely via Django ORM.
* **Smart Dashboard API:** Optimized querying using `select_related()` and `prefetch_related()` to prevent N+1 bottlenecks.
* **Auto-Seeder:** A built-in management command to safely ingest sample records.
* **Robust Admin Panel:** Custom-configured Django admin interfaces for all 12 models.

## 🛠️ Installation Setup

1. **Install Python Dependencies:**
   ```bash
   pip install -r requirements.txt
