esg-alpha-engine/
├── .gitignore             # Vital: Ignore data folders and .env file
├── PRD.md                 # The Living Requirements file we just made
├── README.md              # Project overview for GitHub
├── requirements.txt       # Dependencies (pytorch, transformers, spacy, xgboost)
├── .env                   # Store SEC_API_KEY and GDELT_API_KEY here
│
├── data/                  # DATA LAKE (Never commit to Git)
│   ├── 01_raw/            # Immutable original data (Kaggle CSVs, PDF reports)
│   ├── 02_intermediate/   # Parsed text files from PDFs, Cleaned News snippets
│   └── 03_processed/      # Final "Tall Format" tables ready for XGBoost
│
├── notebooks/             # EXPLORATION (Sandbox)
│   ├── 01_data_exploration.ipynb    # Checking Kaggle data gaps
│   ├── 02_finbert_test.ipynb        # Testing NLP on one PDF
│   └── 03_volatility_analysis.ipynb # Visualizing idiosyncratic vol
│
├── src/                   # THE SOURCE CODE (Production Logic)
│   ├── __init__.py
│   ├── config.py          # Central config (Paths, Hyperparams, Constants)
│   │
│   ├── ingestion/         # Getting Data
│   │   ├── sec_scraper.py      # Connects to EDGAR API
│   │   └── gdelt_loader.py     # Fetches news headlines
│   │
│   ├── nlp_engine/        # The "Refinery"
│   │   ├── text_cleaner.py     # PDF parsing logic
│   │   ├── entity_matcher.py   # spaCy logic (Strict Entity Match)
│   │   └── sentiment.py        # FinBERT-ESG inference logic
│   │
│   ├── features/          # Feature Engineering
│   │   ├── market_features.py  # Beta and Volatility calcs
│   │   ├── divergence.py       # (Internal - External) math
│   │   └── builder.py          # Assembles the master dataframe
│   │
│   └── modeling/          # The XGBoost Logic
│       ├── trainer.py          # Walk-Forward Validation loop
│       └── predict.py          # Inference script
│
└── models/                # ARTIFACTS
    └── xgboost_v1.json    # The saved trained model