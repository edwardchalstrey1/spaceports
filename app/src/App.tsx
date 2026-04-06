import { useMemo } from 'react';
import { MapContainer, TileLayer, Marker, Popup } from 'react-leaflet';
import MarkerClusterGroup from 'react-leaflet-cluster';
import { divIcon } from 'leaflet';
import { MapPin, Globe, ShieldAlert, Rocket } from 'lucide-react';
import { renderToStaticMarkup } from 'react-dom/server';
import 'leaflet/dist/leaflet.css';
import spaceportsData from './data/spaceports.json';

// --- Type Definitions ---
type SpaceportType = 'orbital' | 'suborbital' | 'ballistic' | 'proposed';

interface Spaceport {
  name: string;
  description: string;
  type: SpaceportType;
  lat: number;
  lng: number;
}

// Ensure the data conforms
const spaceports: Spaceport[] = spaceportsData as Spaceport[];

// --- Icon Helpers ---
const createCustomIcon = (type: SpaceportType) => {
  let iconElement;
  let colorClass = '';

  switch (type) {
    case 'orbital':
      iconElement = <Globe size={24} className="text-brand-cyan" />;
      colorClass = 'border-brand-cyan shadow-[0_0_10px_#00ffff] bg-brand-cyan/20';
      break;
    case 'suborbital':
      iconElement = <Rocket size={24} className="text-brand-cyan" />;
      colorClass = 'border-brand-cyan shadow-[0_0_10px_#00ffff] bg-transparent';
      break;
    case 'ballistic':
      iconElement = <ShieldAlert size={24} className="text-slate-400" />;
      colorClass = 'border-slate-500 shadow-[0_0_10px_#64748b] bg-slate-900/50';
      break;
    case 'proposed':
      iconElement = <MapPin size={24} className="text-brand-yellow" />;
      colorClass = 'border-brand-yellow shadow-[0_0_10px_#facc15] bg-brand-yellow/20';
      break;
  }

  const html = renderToStaticMarkup(
    <div className={`w-8 h-8 rounded-full border-2 flex items-center justify-center backdrop-blur-sm ${colorClass} ${type === 'orbital' || type === 'suborbital' ? 'pulse-marker' : ''}`}>
      {iconElement}
    </div>
  );

  return divIcon({
    html,
    className: 'custom-leaflet-icon',
    iconSize: [32, 32],
    iconAnchor: [16, 16],
    popupAnchor: [0, -16]
  });
};

function App() {
  // Pre-compute the icons
  const icons = useMemo(() => ({
    orbital: createCustomIcon('orbital'),
    suborbital: createCustomIcon('suborbital'),
    ballistic: createCustomIcon('ballistic'),
    proposed: createCustomIcon('proposed'),
  }), []);

  return (
    <div className="relative h-screen w-screen overflow-hidden font-sans">
      
      {/* Header Overlay */}
      <header className="absolute top-0 left-0 right-0 z-[1000] p-4 pointer-events-none">
        <div className="max-w-7xl mx-auto flex justify-between items-start">
          <div className="bg-brand-black/80 backdrop-blur-md border border-brand-cyan/30 p-4 rounded-xl shadow-lg shadow-brand-cyan/20 pointer-events-auto">
            <h1 className="font-mono text-xl md:text-3xl font-bold text-white tracking-widest uppercase flex items-center gap-3">
              <Rocket className="text-brand-cyan" />
              Spaceports 2025
            </h1>
            <p className="text-xs md:text-sm text-brand-cyan/80 mt-1 font-mono uppercase tracking-widest max-w-[400px]">
              Orbital and Suborbital Launch Sites of the World
            </p>
          </div>
        </div>
      </header>

      {/* Main Map Content */}
      <MapContainer
        center={[20, 0]}
        zoom={3}
        className="h-full w-full bg-brand-black"
        zoomControl={false}
      >
        <TileLayer
          // Using CartoDB Dark Matter for the requested dark premium aesthetic
          url="https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png"
          attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors &copy; <a href="https://carto.com/attributions">CARTO</a>'
        />

        <MarkerClusterGroup
          chunkedLoading
          maxClusterRadius={50}
          iconCreateFunction={(cluster: any) => {
            const count = cluster.getChildCount();
            return divIcon({
              html: `<div><span>${count}</span></div>`,
              className: 'marker-cluster-custom',
              iconSize: [40, 40]
            });
          }}
        >
          {spaceports.map((port, idx) => (
            // Using a simple conditional fallback for coordinates to prevent leafet crash if valid data not present, although our python data should be fine
            <Marker 
              key={idx} 
              position={[port.lat || 0, port.lng || 0]} 
              icon={icons[port.type] || icons.proposed}
            >
              <Popup className="custom-popup">
                <div className="p-1">
                  <h3 className="font-mono text-lg font-bold text-white mb-1 uppercase tracking-wide border-b border-slate-600 pb-1 flex items-center justify-between">
                    {port.name}
                  </h3>
                  <p className="text-slate-300 text-sm mt-2 leading-relaxed">
                    {port.description}
                  </p>
                  <div className="mt-3 inline-flex items-center gap-1 px-2 py-1 rounded bg-slate-800 border border-slate-700">
                    <span className="w-2 h-2 rounded-full inline-block" style={{
                      backgroundColor: port.type === 'orbital' || port.type === 'suborbital' ? 'var(--color-brand-cyan)' : port.type === 'proposed' ? 'var(--color-brand-yellow)' : '#94a3b8'
                    }}></span>
                    <span className="text-xs uppercase font-mono tracking-wider font-semibold text-slate-300">
                      {port.type}
                    </span>
                  </div>
                </div>
              </Popup>
            </Marker>
          ))}
        </MarkerClusterGroup>
      </MapContainer>

      {/* Legend & Attribution footer Overlay */}
      <footer className="absolute bottom-4 left-4 z-[1000] pointer-events-auto max-w-[calc(100vw-32px)]">
        <div className="bg-brand-black/80 backdrop-blur-md border border-slate-700/50 p-4 rounded-xl shadow-2xl flex flex-col sm:flex-row gap-6 items-start sm:items-center">
          
          <div className="grid grid-cols-2 lg:grid-cols-4 gap-3 text-sm">
            <div className="flex items-center gap-2">
              <div className="w-5 h-5 rounded-full border border-brand-cyan bg-brand-cyan/20 flex items-center justify-center">
                 <Globe size={12} className="text-brand-cyan" />
              </div>
              <span className="text-slate-200">Orbital Launch</span>
            </div>
            
            <div className="flex items-center gap-2">
              <div className="w-5 h-5 rounded-full border border-brand-cyan flex items-center justify-center">
                <Rocket size={12} className="text-brand-cyan" />
              </div>
              <span className="text-slate-200">Suborbital Launch</span>
            </div>

            <div className="flex items-center gap-2">
              <div className="w-5 h-5 rounded-full border border-slate-500 bg-slate-900/50 flex items-center justify-center">
                <ShieldAlert size={12} className="text-slate-400" />
              </div>
              <span className="text-slate-200">Missile Testing</span>
            </div>

            <div className="flex items-center gap-2">
              <div className="w-5 h-5 rounded-full border border-brand-yellow bg-brand-yellow/20 flex items-center justify-center">
                 <MapPin size={12} className="text-brand-yellow" />
              </div>
              <span className="text-slate-200">Proposed Site</span>
            </div>
          </div>

          <div className="sm:border-l border-slate-700 sm:pl-6 text-xs text-slate-400">
            <p>Citation: "Orbital and Suborbital Launch Sites of the World 2025"</p>
            <a href="https://brycetech.com/reports" target="_blank" rel="noreferrer" className="text-brand-cyan hover:underline mt-1 inline-block text-[10px] uppercase font-mono tracking-widest">
              brycetech.com/reports
            </a>
          </div>

        </div>
      </footer>
    </div>
  );
}

export default App;
