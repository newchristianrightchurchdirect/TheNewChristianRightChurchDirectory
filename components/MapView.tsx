'use client'

import { useEffect, useRef } from 'react'
import L from 'leaflet'
import 'leaflet/dist/leaflet.css'

interface Church {
  id: number
  name: string
  denomination: string | null
  city: string
  state: string
  latitude: number | null
  longitude: number | null
  zionistStance: string
  culturalEngagement: string
}

// Markers follow the directory's primary axis (cultural engagement), not Zionism.
const POSITION_CLASS: Record<string, string> = {
  transformationalist: 'transformationalist',
  single_issue: 'single-issue',
  limited_mission: 'limited-mission',
  quietist: 'quietist',
  unknown: 'unknown',
}

interface MapViewProps {
  churches: Church[]
  activeId?: number | null
  onSelect?: (id: number) => void
  /** Centre the map on the congregation when exactly one is shown (the church detail page).
   *  Off by default so the directory keeps its national view while filtering. */
  focusSingle?: boolean
  /** Zoom used with focusSingle. Lower it when the position is only the town. */
  singleZoom?: number
}

export default function MapView({ churches, activeId = null, onSelect, focusSingle = false, singleZoom = 13 }: MapViewProps) {
  const containerRef = useRef<HTMLDivElement>(null)
  const mapRef = useRef<L.Map | null>(null)
  const markersRef = useRef<Record<number, L.Marker>>({})
  const onSelectRef = useRef(onSelect)

  useEffect(() => { onSelectRef.current = onSelect }, [onSelect])

  useEffect(() => {
    if (!containerRef.current || mapRef.current) return

    const map = L.map(containerRef.current, {
      center: [39.5, -98.5],
      zoom: 4,
      zoomControl: false,
      attributionControl: true,
      scrollWheelZoom: true,
      minZoom: 3,
      maxZoom: 18,
    })

    // OpenStreetMap's own tiles: free and keyless. CARTO, used before, began stamping
    // "API KEY REQUIRED" across every tile. The visible credit is a condition of use.
    L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
      attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
      maxZoom: 19,
      className: 'map-tiles',
    }).addTo(map)

    mapRef.current = map

    return () => {
      map.remove()
      mapRef.current = null
      markersRef.current = {}
    }
  }, [])

  useEffect(() => {
    const map = mapRef.current
    if (!map) return

    Object.values(markersRef.current).forEach(m => m.remove())
    markersRef.current = {}

    const withCoords = churches.filter(c => c.latitude != null && c.longitude != null)
    withCoords.forEach(church => {
      const positionClass = POSITION_CLASS[church.culturalEngagement] || 'unknown'
      // The hit area is 24x24 (the minimum comfortable touch target); the visible dot stays
      // 12px and is centred inside it by `.church-marker`'s margin. Anchoring at the centre of
      // the 24px box keeps the dot itself exactly on the coordinate.
      const icon = L.divIcon({
        className: '',
        html: `<div class="church-marker ${positionClass}" data-id="${church.id}"></div>`,
        iconSize: [24, 24],
        iconAnchor: [12, 12],
      })
      // Leaflet gives every interactive marker role="button" and tabindex="0", so each one
      // needs its own accessible name or a screen reader announces 4,000 bare "button"s.
      const label = `${church.name}, ${church.city}, ${church.state}`
      const marker = L.marker([church.latitude!, church.longitude!], {
        icon,
        title: label,
        alt: label,
      }).addTo(map)
      marker.getElement()?.setAttribute('aria-label', label)
      const denom = church.denomination ? `${church.denomination} &middot; ` : ''
      marker.bindPopup(
        `<div class="popup-name">${church.name}</div>
         <div class="popup-meta">${denom}${church.city}, ${church.state}</div>
         <div class="popup-link">View Details &rarr;</div>`,
        { closeButton: false, offset: [0, -4] }
      )
      marker.on('click', () => onSelectRef.current?.(church.id))
      markersRef.current[church.id] = marker
    })

    if (focusSingle && withCoords.length === 1) {
      const only = withCoords[0]
      map.setView([only.latitude!, only.longitude!], singleZoom)
    }
  }, [churches, focusSingle, singleZoom])

  useEffect(() => {
    Object.entries(markersRef.current).forEach(([id, m]) => {
      const el = m.getElement()?.querySelector('.church-marker')
      if (!el) return
      if (Number(id) === activeId) el.classList.add('active')
      else el.classList.remove('active')
    })
  }, [activeId])

  const zoom = (delta: number) => {
    const m = mapRef.current
    if (m) m.setZoom(m.getZoom() + delta)
  }

  return (
    <section className="map-region">
      <div className="map-frame">
        <div ref={containerRef} className="map-canvas" />
        <div className="map-corner tl">Fig. 01 &middot; United States</div>
        <div className="map-corner tr">Mercator Projection</div>
        <div className="map-corner bl">Updated &middot; MMXXVI</div>
        <div className="map-corner br">Scale ‖ Variable</div>

        <div className="map-zoom">
          <button onClick={() => zoom(1)} aria-label="Zoom in">+</button>
          <button onClick={() => zoom(-1)} aria-label="Zoom out">&minus;</button>
        </div>

        <div className="map-legend">
          <div className="map-legend-title">Legend</div>
          <div className="legend-item"><span className="legend-dot" style={{ background: 'var(--oxblood)' }} />Qualifying</div>
          <div className="legend-item"><span className="legend-dot" style={{ background: 'var(--brass)' }} />Single Issue or Limited</div>
          <div className="legend-item"><span className="legend-dot" style={{ background: 'var(--ink)' }} />Quietist</div>
          <div className="legend-item"><span className="legend-dot" style={{ background: 'var(--ink-mute)' }} />Unresearched</div>
        </div>
      </div>
    </section>
  )
}
