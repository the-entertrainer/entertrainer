/**
 * What goes into each film: its series' intro if it has one, the opening card, then the shots in order.
 * `at` in a captions file is counted from the first shot; the tool moves it on
 * by the length of the opening card.
 */
const DISCLAIMER = {
  poub: [
    {
      ground: '#FF4A1C', ink: '#17181B', seconds: 5, mark: '18+',
      title: 'For adults only.',
      text: ['Violence, drug use, smoking and crime.'],
      foot: ['Tobacco causes cancer. Tobacco kills. Say no to drugs.', 'तंबाकू से कैंसर होता है। तंबाकू जानलेवा है। नशे को ना कहें।']
    },
    {
      ground: '#17181B', ink: '#F4EEDF', seconds: 5,
      title: 'None of this is real.',
      text: ['The characters are animals and the story is made up. Any likeness to real people, places or events is a coincidence.', 'It is made for entertainment only, and does not encourage anything you see in it.']
    },
    {
      ground: '#C8B8FF', ink: '#17181B', seconds: 7,
      title: 'Inspired by Animals.',
      text: ['The HBO series created by Phil Matarese and Mike Luciano. We love it. We are not connected to it or endorsed by it, and our story and characters are our own.'],
      foot: ['Made in India, under the freedom of speech and expression in Article 19(1)(a) of the Constitution.']
    }
  ],
  'mind-en': [
    {
      ground: '#FFCF33', ink: '#17181B', seconds: 6,
      title: 'A made-up story about a real habit.',
      text: ['Made to entertain and explain. It is not medical, financial or legal advice.'],
      foot: ['Set in the world of Pigeons of U Block, a series inspired by HBO’s Animals. Not connected to it or endorsed by it.']
    }
  ],
  'mind-hi': [
    {
      ground: '#FFCF33', ink: '#17181B', seconds: 6, hindi: true,
      title: 'कहानी बनाई हुई है, आदत असली है।',
      text: ['यह फ़िल्म मनोरंजन और समझाने के लिए है। यह डॉक्टरी, पैसों की या क़ानूनी सलाह नहीं है।'],
      foot: ['यह Pigeons of U Block की दुनिया में बनी है, जो HBO की सीरीज़ Animals. से प्रेरित है। उससे हमारा कोई संबंध नहीं है।']
    }
  ]
}

export const FILMS = {
  'pigeons-of-u-block-1': {
    open: DISCLAIMER.poub,
    // Naveen's own final cut, with its music, ending where the music stops (226.2s). It runs at 30 frames a second.
    fps: 30,
    shots: ['ep01_final.mp4'],
    captions: { 'pigeons-of-u-block-1-en': 'pigeons-of-u-block-1-en.txt' }
  },
  'pigeons-of-u-block-2': {
    open: DISCLAIMER.poub,
    // The finished film, with its score, the act-break ident and the end card.
    shots: ['ep02_final.mp4'],
    captions: { 'pigeons-of-u-block-2-en': 'pigeons-of-u-block-2-en.txt' }
  },
  'sunk-cost-hi': { intro: 'braincurd-hi.mp4', open: DISCLAIMER['mind-hi'], shots: ['sunk_cost-hi.mp4'], captions: { 'sunk-cost-hi': 'sunk_cost-hi.vtt' } },
  'sunk-cost-en': { intro: 'braincurd-en.mp4', open: DISCLAIMER['mind-en'], shots: ['sunk_cost-en.mp4'], captions: { 'sunk-cost-en': 'sunk_cost-en.vtt' } },
  'spotlight-hi': { intro: 'braincurd-hi.mp4', open: DISCLAIMER['mind-hi'], shots: ['spotlight-hi.mp4'], captions: { 'spotlight-hi': 'spotlight-hi.vtt' } },
  'spotlight-en': { intro: 'braincurd-en.mp4', open: DISCLAIMER['mind-en'], shots: ['spotlight-en.mp4'], captions: { 'spotlight-en': 'spotlight-en.vtt' } },
  'dunning-kruger-hi': { intro: 'braincurd-hi.mp4', open: DISCLAIMER['mind-hi'], shots: ['dunning_kruger-hi.mp4'], captions: { 'dunning-kruger-hi': 'dunning_kruger-hi.vtt' } },
  'dunning-kruger-en': { intro: 'braincurd-en.mp4', open: DISCLAIMER['mind-en'], shots: ['dunning_kruger-en.mp4'], captions: { 'dunning-kruger-en': 'dunning_kruger-en.vtt' } },
  'zeigarnik-hi': { intro: 'braincurd-hi.mp4', open: DISCLAIMER['mind-hi'], shots: ['zeigarnik-hi.mp4'], captions: { 'zeigarnik-hi': 'zeigarnik-hi.vtt' } },
  'zeigarnik-en': { intro: 'braincurd-en.mp4', open: DISCLAIMER['mind-en'], shots: ['zeigarnik-en.mp4'], captions: { 'zeigarnik-en': 'zeigarnik-en.vtt' } },
  'bamboo-hi': { intro: 'braincurd-hi.mp4', open: DISCLAIMER['mind-hi'], shots: ['bamboo-hi.mp4'], captions: { 'bamboo-hi': 'bamboo-hi.vtt' } },
  'bamboo-en': { intro: 'braincurd-en.mp4', open: DISCLAIMER['mind-en'], shots: ['bamboo-en.mp4'], captions: { 'bamboo-en': 'bamboo-en.vtt' } },
  'curse-of-knowledge-hi': { intro: 'braincurd-hi.mp4', open: DISCLAIMER['mind-hi'], shots: ['song-hi.mp4'], captions: { 'curse-of-knowledge-hi': 'song-hi.vtt' } },
  'curse-of-knowledge-en': { intro: 'braincurd-en.mp4', open: DISCLAIMER['mind-en'], shots: ['song-en.mp4'], captions: { 'curse-of-knowledge-en': 'song-en.vtt' } },
  'people-pleasing-hi': { intro: 'braincurd-hi.mp4', open: DISCLAIMER['mind-hi'], shots: ['feathers-hi.mp4'], captions: { 'people-pleasing-hi': 'feathers-hi.vtt' } },
  'people-pleasing-en': { intro: 'braincurd-en.mp4', open: DISCLAIMER['mind-en'], shots: ['feathers-en.mp4'], captions: { 'people-pleasing-en': 'feathers-en.vtt' } }
}
