# Firebase Project Setup

This repository contains the source code for the Firebase project `liberty-hub3-66644846-10a64`.

## Deployment

To deploy this project to Firebase Hosting:

1. Install Firebase CLI:
   ```bash
   npm install -g firebase-tools
   ```

2. Login to Firebase:
   ```bash
   firebase login
   ```

3. Initialize the project (if not already done):
   ```bash
   firebase init
   ```

4. Deploy:
   ```bash
   firebase deploy
   ```

## Structure

- `firebase.json`: Configuration for Firebase Hosting.
- `.firebaserc`: Project alias configuration.
- `public/`: Directory containing static files to be served.
