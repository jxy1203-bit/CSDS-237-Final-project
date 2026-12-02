# Spotify Listening History App
## Getting Started
1. Install dependencies:
```bash
pip install -r requirements.txt
```
2. Add your Spotify client ID & secret from [here](https://developer.spotify.com/dashboard) to the .env.example file, and rename it to .env
      (Bren Nakata's credentials will be included in the comment of the assignment in case premium credentials are needed)
3. Run the app:
```bash
streamlit run app.py
```
4. Upload your own spotify data that can be retrieved [here](https://www.spotify.com/us/account/privacy/), or try it out using the sample data in the sample_data directory

## Team Responsibilities
Bren:
- Recommendation system
- Exception handling
- Documentation
- Unit tests

Jiye:
- User data visualization
- Read user data from json file
- Streamlit interface
