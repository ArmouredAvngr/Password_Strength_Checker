# Password Strength & Entropy Auditor

A lightweight, zero-dependency Python command-line utility that evaluates password security using information theory, calculating dynamic character-pool Shannon entropy and estimating real-world brute-force crack times.

## 🔐 Features
* **Dynamic Character Pool Detection:** Automatically scans passwords across lowercase letters (`a–z`), uppercase letters (`A–Z`), digits (`0–9`), and special symbols (`string.punctuation`) to compute the true search space.
* **Shannon Entropy Calculation:** Uses base-2 logarithmic modeling ($E = L \times \log_2(R)$) to quantify password unpredictability in bits.
* **Real-World Crack-Time Estimator:** Models brute-force resistance against a modern offline cracking rig ($10^{11}$ guesses/second) and formats results into human-readable units (instant, seconds, minutes, hours, days, or years).
* **Zero External Dependencies:** Built strictly using Python's built-in `math` and `string` modules.

## 📐 How It Works

| Component / Metric | Formula / Threshold | Technical Implementation |
| :--- | :--- | :--- |
| **Character Pool ($R$)** | `26` to `94` characters | Checks character membership via generator expressions and `any()` across ASCII buckets. |
| **Entropy ($E$)** | $E = L \times \log_2(R)$ | Multiplies password length ($L$) by $\log_2(R)$ via `math.log2()` to measure bit strength. |
| **Search Space** | $2^E$ combinations | Computes total keyspace combinations required for an exhaustive brute-force search. |
| **Crack Time** | $\frac{2^E}{10^{11}}$ seconds | Converts raw seconds into scaled time tiers from `< 1 second` up to `years`. |

## 🚀 How to Use

### Run via Python (Windows / macOS / Linux)
*No external libraries required—uses Python's built-in `math` and `string` modules.*

1. Clone or download this repository (`Password_Auditor.py`).
2. Run the script in your terminal or IDE:
   ```bash
   python Password_Auditor.py
   ```
3. Enter any password when prompted to view its bit entropy and estimated brute-force crack time.

## 🔮 Future Upgrades
* **Leaked Password Dictionary Lookup:** Integrating a local database of top leaked passwords using a Python `set` ($O(1)$ hash-table lookup) to flag compromised credentials instantly.
* **Keyboard-Walk & Pattern Detection:** Adding sliding-window checks for predictable sequences (e.g., `qwerty`, `asdfghjkl`, `12345`) that fool purely mathematical entropy models.
* **Tkinter Desktop GUI:** Wrapping the auditor in a standalone desktop interface with a live strength meter and `.exe` release.

If you have any problems with the script, or any ideas for upgrades, message me so I can implement them.
