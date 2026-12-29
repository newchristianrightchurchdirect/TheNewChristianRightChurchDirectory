'use client'

import { useState } from 'react'
import dynamic from 'next/dynamic'
import Link from 'next/link'
import { pastorName } from '@/lib/pastor-name'
import { hasFlag } from '@/lib/record-flags'

const MapView = dynamic(() => import('@/components/MapView'), { ssr: false })

interface Church {
  id: number
  name: string
  denomination: string | null
  address: string
  city: string
  state: string
  zip: string | null
  latitude: number | null
  longitude: number | null
  website: string | null
  phone: string | null
  email: string | null
  zionistStance: string
  culturalEngagement: string
  abolitionStance: string
  notablePeople: string | null
  theologicalNotes: string | null
  description: string | null
  recordFlag: string | null
  genderStance: string | null
  leadership: string | null
  upvotes: number
}

const REPORT_REASONS = [
  { value: 'wrong_stance', label: 'Cultural-engagement position is incorrect' },
  { value: 'wrong_zionist', label: 'Zionist stance is incorrect' },
  { value: 'wrong_info', label: 'Other information is wrong' },
  { value: 'closed', label: 'Church is permanently closed' },
  { value: 'duplicate', label: 'Duplicate listing' },
  { value: 'other', label: 'Other' },
]

const POSITION: Record<string, { cls: string; label: string }> = {
  transformationalist: { cls: 'transformationalist', label: '† Transformational' },
  single_issue: { cls: 'single-issue', label: 'Single Issue' },
  limited_mission: { cls: 'limited-mission', label: 'Limited Mission' },
  quietist: { cls: 'quietist', label: 'Quietist' },
  unknown: { cls: 'unknown', label: 'Unverified' },
}

// Secondary indicators, shown alongside the primary badge.
const INDICATORS: Record<string, { cls: string; label: string }> = {
  anti: { cls: 'anti-zionist', label: 'Anti-Zionist' },
  yes: { cls: 'zionist', label: 'Zionist' },
}

export default function ChurchDetail({ church }: { church: Church }) {
  const id = church.id
  const [upvotes, setUpvotes] = useState(church.upvotes)
  const [hasVoted, setHasVoted] = useState(false)
  const [showReport, setShowReport] = useState(false)
  const [reportReason, setReportReason] = useState('')
  const [reportDetails, setReportDetails] = useState('')
  const [reportStatus, setReportStatus] = useState<'idle' | 'sending' | 'sent'>('idle')

  const handleUpvote = async () => {
    if (hasVoted) return
    setHasVoted(true)
    setUpvotes(prev => prev + 1)
    await fetch(`/api/churches/${id}/upvote`, { method: 'POST' })
  }

  const handleReport = async () => {
    if (!reportReason) return
    setReportStatus('sending')
    await fetch(`/api/churches/${id}/report`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ reason: reportReason, details: reportDetails }),
    })
    setReportStatus('sent')
  }

  const noPublicInfo = church.culturalEngagement === 'unknown' && hasFlag(church.recordFlag, 'no_public_info')
  const position = noPublicInfo
    ? { cls: 'unknown', label: 'No public info found' }
    : POSITION[church.culturalEngagement] || POSITION.unknown
  const approximateLocation = hasFlag(church.recordFlag, 'location_approximate')
  const pastor = pastorName(church.leadership, church.theologicalNotes)

  return (
    <div>
      {church.latitude != null && church.longitude != null && (
        <div style={{ height: '32vh', minHeight: 240, position: 'relative', borderBottom: '1px solid var(--ink)' }}>
          <MapView churches={[church]} focusSingle singleZoom={approximateLocation ? 10 : 13} />
        </div>
      )}
      {approximateLocation && (
        <p style={{ margin: '8px 16px 0', textAlign: 'center', fontSize: 13, color: 'var(--ink-mute)' }}>
          Approximate location. We know the town but not the street address.
        </p>
      )}

      <article className="page-wrap" style={{ maxWidth: 820 }}>
        <Link href="/" className="back-link" style={{ marginBottom: 24, marginTop: 0 }}>&larr; Back to Directory</Link>

        {/* The specific disqualifying reason, where one has been recorded. Shown above the general
            caveat because it is more informative than "does not meet the standard" alone. */}
        {church.recordFlag?.includes('womens_ordination') && (
          <div className="listing-caveat">
            <strong>Does not meet the standard: denomination ordains women.</strong> This
            congregation belongs to a body that ordains women to the pastoral office, or leaves
            the question to the local church. This directory holds that the office is restricted
            to men.
            {(church.genderStance === 'complementarian' || church.genderStance === 'patriarchal') && (
              <>
                {' '}
                <em>
                  Note that this congregation&rsquo;s own practice is {church.genderStance} — it
                  restricts the pastoral office to men. The mark records its denomination&rsquo;s
                  position, not its own.
                </em>
              </>
            )}
          </div>
        )}

        {church.culturalEngagement !== 'transformationalist' && (
          <div className="listing-caveat">
            {noPublicInfo ? (
              <>
                <strong>No public information found.</strong> We looked for this congregation and
                found no website or published sermons that show where it stands. This says nothing
                about what it believes. If you know this church, use <em>Report Listing</em> below to tell us more.
              </>
            ) : church.culturalEngagement === 'unknown' ? (
              <>
                <strong>Not yet classified.</strong> This congregation has not been researched
                closely enough to say whether it meets this directory&rsquo;s standard. Its
                presence here records that it is on file — nothing more.
              </>
            ) : church.culturalEngagement === 'single_issue' ? (
              <>
                <strong>Does not meet the standard.</strong> This congregation was examined and
                acts publicly on <strong>one</strong> question — usually abortion, and usually
                because its pastor signed an equal-protection statement. That act is real and is
                recorded in full below. But it is not evidence that the church acts corporately
                across public questions, and this directory does not treat it as such.
              </>
            ) : (
              <>
                <strong>Does not meet the standard.</strong> This congregation was examined and
                does not act corporately on public questions
                {church.culturalEngagement === 'quietist'
                  ? ', treating political engagement as outside the church’s calling.'
                  : '. Its published mission is limited to worship, teaching, fellowship and mercy;' +
                    ' no claim on the civil order was found. That records what the church says about' +
                    ' itself — it is not a finding that the church positively opposes such engagement.'}
                {' '}It is listed to record that it was looked into, not to commend it.
              </>
            )}
          </div>
        )}

        <header style={{ paddingBottom: 24, borderBottom: '1px solid var(--ink)', marginBottom: 0 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', gap: 24, flexWrap: 'wrap' }}>
            <div style={{ flex: 1, minWidth: 0 }}>
              <div style={{ fontFamily: 'var(--mono)', fontSize: 11, letterSpacing: '0.18em', textTransform: 'uppercase', color: 'var(--ink-mute)', marginBottom: 10 }}>
                &sect; Congregation Profile
              </div>
              <h1 className="page-h1" style={{ fontSize: 'clamp(36px, 4.5vw, 56px)', marginBottom: 10 }}>{church.name}</h1>
              <p style={{ fontFamily: 'var(--serif)', fontStyle: 'italic', fontSize: 18, color: 'var(--ink-soft)' }}>
                {church.city}, {church.state}{church.denomination ? ` · ${church.denomination}` : ''}
              </p>
            </div>
            <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'flex-end', gap: 6 }}>
              <div className={`church-tag ${position.cls}`} style={{ fontSize: 11, padding: '6px 12px' }}>
                {position.label}
              </div>
              {church.abolitionStance === 'pro_abolition' && (
                <div className="church-tag indicator abolition" style={{ fontSize: 10, padding: '4px 10px' }}>Abolitionist</div>
              )}
              {INDICATORS[church.zionistStance] && (
                <div className={`church-tag indicator ${INDICATORS[church.zionistStance].cls}`} style={{ fontSize: 10, padding: '4px 10px' }}>
                  {INDICATORS[church.zionistStance].label}
                </div>
              )}
            </div>
          </div>
        </header>

        {church.description && (
          <section style={{ padding: '32px 0', borderBottom: '1px solid var(--rule)' }}>
            <h2 style={{ fontFamily: 'var(--mono)', fontSize: 10, letterSpacing: '0.18em', textTransform: 'uppercase', color: 'var(--ink-mute)', marginBottom: 12, fontWeight: 500 }}>
              Confession &amp; Conviction
            </h2>
            <p style={{ fontFamily: 'var(--serif)', fontSize: 18, lineHeight: 1.6, color: 'var(--ink-soft)' }}>
              {church.description}
            </p>
          </section>
        )}

        <section style={{ padding: '32px 0', borderBottom: '1px solid var(--rule)' }}>
          <h2 style={{ fontFamily: 'var(--mono)', fontSize: 10, letterSpacing: '0.18em', textTransform: 'uppercase', color: 'var(--ink-mute)', marginBottom: 18, fontWeight: 500 }}>
            At a Glance
          </h2>
          <div className="detail-stat-grid">
            <div className="detail-stat">
              <div className="detail-stat-label">Position</div>
              <div className="detail-stat-value" style={{ fontSize: 16, textTransform: 'uppercase', fontFamily: 'var(--mono)', letterSpacing: '0.1em' }}>
                {position.label.replace('† ', '')}
              </div>
            </div>
            <div className="detail-stat">
              <div className="detail-stat-label">Denomination</div>
              <div className="detail-stat-value" style={{ fontSize: 16 }}>{church.denomination || '—'}</div>
            </div>
            <div className="detail-stat">
              <div className="detail-stat-label">Pastor</div>
              <div className="detail-stat-value" style={{ fontSize: 16 }}>{pastor || '—'}</div>
            </div>
            <div className="detail-stat">
              <div className="detail-stat-label">Upvotes</div>
              <div className="detail-stat-value">{upvotes}</div>
            </div>
          </div>
        </section>

        <section style={{ padding: '32px 0', borderBottom: '1px solid var(--rule)' }}>
          <h2 style={{ fontFamily: 'var(--mono)', fontSize: 10, letterSpacing: '0.18em', textTransform: 'uppercase', color: 'var(--ink-mute)', marginBottom: 12, fontWeight: 500 }}>
            Contact
          </h2>
          <p style={{ fontFamily: 'var(--mono)', fontSize: 12, lineHeight: 2, color: 'var(--ink-soft)' }}>
            ADDRESS ‖ {church.address}, {church.city}, {church.state}{church.zip ? ` ${church.zip}` : ''}<br />
            TELEPHONE ‖ {church.phone ? <a href={`tel:${church.phone}`} style={{ borderBottom: '1px solid var(--rule)' }}>{church.phone}</a> : 'not listed'}<br />
            EMAIL ‖ {church.email ? <a href={`mailto:${church.email}`} style={{ borderBottom: '1px solid var(--rule)' }}>{church.email}</a> : 'not listed'}<br />
            WEBSITE ‖ {church.website ? <a href={church.website} target="_blank" rel="noopener noreferrer" style={{ borderBottom: '1px solid var(--brass)', color: 'var(--brass-deep)' }}>{church.website}</a> : 'not listed'}
          </p>
        </section>

        {church.notablePeople && (
          <section style={{ padding: '32px 0', borderBottom: '1px solid var(--rule)' }}>
            <h2 style={{ fontFamily: 'var(--mono)', fontSize: 10, letterSpacing: '0.18em', textTransform: 'uppercase', color: 'var(--ink-mute)', marginBottom: 12, fontWeight: 500 }}>
              Notable People
            </h2>
            <ul className="notable-people">
              {church.notablePeople.split(' | ').map((person, i) => (
                <li key={i}>{person}</li>
              ))}
            </ul>
          </section>
        )}

        {church.theologicalNotes && church.theologicalNotes !== church.description && (
          <section style={{ padding: '32px 0', borderBottom: '1px solid var(--rule)' }}>
            <h2 style={{ fontFamily: 'var(--mono)', fontSize: 10, letterSpacing: '0.18em', textTransform: 'uppercase', color: 'var(--ink-mute)', marginBottom: 12, fontWeight: 500 }}>
              Editor&apos;s Note
            </h2>
            <p style={{ fontFamily: 'var(--serif)', fontStyle: 'italic', fontSize: 16, lineHeight: 1.6, color: 'var(--ink-soft)' }}>
              {church.theologicalNotes}
            </p>
          </section>
        )}

        <div style={{ display: 'flex', gap: 10, padding: '24px 0', flexWrap: 'wrap' }}>
          <button
            onClick={handleUpvote}
            disabled={hasVoted}
            className="btn"
            style={{ flex: '0 1 auto', minWidth: 160, opacity: hasVoted ? 0.6 : 1 }}
          >
            {hasVoted ? `\u2713 ${upvotes} Upvotes` : `\u25B2 Upvote (${upvotes})`}
          </button>
          <button
            onClick={() => setShowReport(s => !s)}
            className="btn"
            style={{ flex: '0 1 auto', minWidth: 160, color: 'var(--oxblood)', borderColor: 'var(--oxblood)' }}
          >
            Report Listing
          </button>
          {church.website && (
            <a href={church.website} target="_blank" rel="noopener noreferrer" className="btn primary" style={{ flex: '1 1 auto', minWidth: 200 }}>
              Visit Website &rarr;
            </a>
          )}
        </div>

        {showReport && (
          <section style={{ padding: '24px', border: '1px solid var(--ink)', background: 'var(--paper)', marginTop: 12 }}>
            {reportStatus === 'sent' ? (
              <p style={{ fontFamily: 'var(--serif)', fontStyle: 'italic', color: 'var(--ink-soft)' }}>
                Thank you. Your report has been submitted for review.
              </p>
            ) : (
              <>
                <h3 style={{ fontFamily: 'var(--mono)', fontSize: 11, letterSpacing: '0.18em', textTransform: 'uppercase', color: 'var(--ink-mute)', marginBottom: 12 }}>
                  Report this listing
                </h3>
                <div className="form-fields">
                  <div className="field">
                    <div className="field-label"><span>Reason</span></div>
                    <select aria-label="Reason for report" value={reportReason} onChange={e => setReportReason(e.target.value)}>
                      <option value="">Select a reason&hellip;</option>
                      {REPORT_REASONS.map(r => <option key={r.value} value={r.value}>{r.label}</option>)}
                    </select>
                  </div>
                  <div className="field">
                    <div className="field-label"><span>Details</span><span className="opt">optional</span></div>
                    <textarea
                      value={reportDetails}
                      onChange={e => setReportDetails(e.target.value)}
                      placeholder="Additional context&hellip;"
                      maxLength={500}
                    />
                  </div>
                  <button
                    onClick={handleReport}
                    disabled={!reportReason || reportStatus === 'sending'}
                    className="btn-submit"
                    style={{ alignSelf: 'flex-start' }}
                  >
                    {reportStatus === 'sending' ? 'Sending\u2026' : 'Submit Report'}
                  </button>
                </div>
              </>
            )}
          </section>
        )}
      </article>
    </div>
  )
}
