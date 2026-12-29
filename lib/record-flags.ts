// The recordFlag vocabulary. Flags were free text, which is how "closed_hidden" ended up
// meaning nothing anywhere and a closed congregation stayed published. Anything not listed
// here still displays, but as an unrecognised flag so it gets noticed rather than ignored.

export type FlagDef = {
  key: string
  label: string
  /** Held flags keep a row off the directory and out of the submissions queue. */
  held: boolean
  description: string
}

export const RECORD_FLAGS: FlagDef[] = [
  { key: 'duplicate_of', label: 'Duplicate', held: true,
    description: 'Already present under another id. Merge anything unique into the survivor, then delete.' },
  { key: 'closed', label: 'Closed', held: true,
    description: 'Congregation has dissolved or stopped meeting.' },
  { key: 'review_nonfit', label: 'Out of scope', held: true,
    description: 'Reviewed and judged not to belong in this directory.' },
  { key: 'in_transition', label: 'In transition', held: false,
    description: 'Renaming, merging or relocating — verify before citing.' },
  { key: 'denom_ambiguous', label: 'Denomination unclear', held: false,
    description: 'Sources disagree on affiliation.' },
  { key: 'denom_verify', label: 'Denomination unverified', held: false,
    description: 'Affiliation taken from a single weak source.' },
  { key: 'denom_corrected', label: 'Denomination corrected', held: false,
    description: 'Affiliation was wrong and has been fixed.' },
  { key: 'verify_stance', label: 'Stance needs verifying', held: false,
    description: 'A recorded stance rests on thin evidence.' },
  { key: 'signature_only', label: 'Signature only', held: false,
    description: 'Abolition is evidenced by the pastor signing a public equal-protection statement, but the congregation has not otherwise been researched — denomination, eschatology and the remaining markers are unset and the church has not been read on its own terms.' },
  { key: 'partial_research', label: 'Partly researched', held: false,
    description: 'Something public about this church (a site, sermons, a listing) is still to be read.' },
  { key: 'no_public_info', label: 'No public information found', held: false,
    description: 'Searched, and nothing it has published could be found: no working website and no sermons. The church is real, but its stances cannot be established until it answers or publishes something. Not a finding about what it believes.' },
  { key: 'womens_ordination', label: 'Denomination ordains women', held: false,
    description: 'The congregation belongs to a body that ordains women or leaves the question to the local church. This records the DENOMINATION’S position, not necessarily this congregation’s — several churches carrying this flag are themselves complementarian, and their records say so.' },
  { key: 'website_removed', label: 'Website gone', held: false,
    description: 'Site no longer resolves; contact details may be stale.' },
  { key: 'city_is_county', label: 'City field holds a county', held: false,
    description: 'A bulk import put the COUNTY in the city field ("Stark County"), and no zip or street address was available to recover the real city. The location is roughly right but not a city, and any code that matches on city will silently miss this row — which is how several duplicates hid. Fix the city before trusting a city-based match.' },
  { key: 'location_approximate', label: 'Map position approximate', held: false,
    description: 'Placed on the map at its town, ZIP code or county because no usable street address is known. Not the building.' },
  { key: 'location_conflict', label: 'Location fields disagree', held: false,
    description: 'The state, zip and city on this row do not agree with one another — e.g. an Alabama row carrying a Pennsylvania zip. One of them is wrong and it has not been established which.' },
  { key: 'pastor_vacant', label: 'Pulpit vacant', held: false, description: 'No settled pastor.' },
  { key: 'corrected', label: 'Corrected', held: false, description: 'Record has been through a correction pass.' },
  { key: 'added_via_ar_list', label: 'From AR list', held: false, description: 'Sourced from the abolitionist-orgs list.' },
  { key: 'added_via_crosscheck', label: 'From cross-check', held: false, description: 'Found while cross-referencing another source.' },
  { key: 'denominational_coverage', label: 'Coverage import — unverified', held: false,
    description:
      'Added from a conservative denomination\'s own roster so that the directory can show it has ' +
      'covered that body, NOT because anything about this congregation has been established. It is ' +
      'UNVERIFIED: no stance is set, no marker is claimed, and the four-source standard has not been ' +
      'applied. The only thing its presence asserts is that the church exists and belongs to a body ' +
      'that meets the directory\'s minimum conservative test — complementarian and not LGBT-affirming. ' +
      'Never read one of these rows as a finding, and never cite a count of them as evidence of a ' +
      'regional pattern.' },
]

const BY_KEY = new Map(RECORD_FLAGS.map(f => [f.key, f]))

/** Split a ';'-separated recordFlag into its parts, resolving known definitions. */
export function parseFlags(recordFlag: string | null | undefined) {
  if (!recordFlag) return []
  return recordFlag.split(';').map(raw => raw.trim()).filter(Boolean).map(raw => {
    const key = raw.split(':')[0]
    const def = BY_KEY.get(key)
    const targetId = key === 'duplicate_of' ? raw.split(':')[1] : undefined
    return {
      raw,
      key,
      targetId,
      label: def ? (targetId ? `${def.label} of #${targetId}` : def.label) : `Unrecognised: ${raw}`,
      held: def?.held ?? false,
      known: !!def,
      description: def?.description ?? 'Not part of the flag vocabulary — check whether it is a typo.',
    }
  })
}

/** True when any flag on the row should keep it off the public directory. */
export function isHeldFlag(recordFlag: string | null | undefined) {
  return parseFlags(recordFlag).some(f => f.held)
}

/** True when the row carries this flag. */
export function hasFlag(recordFlag: string | null | undefined, key: string) {
  return parseFlags(recordFlag).some(f => f.key === key)
}
