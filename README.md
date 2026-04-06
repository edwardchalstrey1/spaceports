# Spaceports of the World 2025

See the live website at https://spaceports.vercel.app/

An interactive map application presenting the orbital and suborbital launch sites of the world, updated for 2025. It uses the visual data established by BryceTech to provide a dynamic interface displaying spaceport locations, categorizing them by launch type (Orbital, Suborbital, Ballistic Missile testing, and Proposed sites). 

The web application is built with React, Leaflet, and standard Vite tooling, resulting in a premium glass-morphic dark aesthetic with interactive clustering.

## Getting Started

To run the application locally, follow these steps:

### Prerequisites
- Node.js (v18+)
- npm or yarn

### Installation
1. Clone this repository or open the project folder.
2. Navigate to the `app` directory where the frontend code resides:
   ```bash
   cd app
   ```
3. Install the dependencies:
   ```bash
   npm install --legacy-peer-deps
   ```
   *(Note: The `--legacy-peer-deps` flag may be necessary if there are specific version matching requirements with `react-leaflet-cluster` and your local React installation)*

### Development Server
Start the Vite development server to view the app locally:
```bash
npm run dev
```
Then, open your browser and navigate to `http://localhost:5173`.

### Production Build
To create a production-ready bundle suitable for deployment to Vercel or similar platforms:
```bash
npm run build
```
The built files will be located in the `app/dist` directory.

## Data Source
The visual and geographical data is derived from the **"Orbital and Suborbital Launch Sites of the World 2025"** graphic from BryceTech.

*Citation: brycetech.com/reports*
