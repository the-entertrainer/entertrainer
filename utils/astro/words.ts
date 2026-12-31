/**
 * The forecast, in plain words. The shape is what Indian horoscope readers know: General, Love,
 * Career, Money, Health, a couple of short sentences each, said to "you", no jargon.
 * Which lines you get comes from tradition (where today's Moon sits from yours, and your tara).
 * They are readings, not facts, so they say "may", and the Money and Health lines only
 * describe a mood and never tell you what to do.
 */
import type { Graha } from './engine'

export const AREAS = ['General', 'Love', 'Career', 'Money', 'Health'] as const

/** By the Moon's place counted from your Moon sign, 1 to 12. */
export const HOUSES: ReadonlyArray<readonly [string, string, string, string, string]> = [
  ['You may feel more like yourself today, and people will notice your mood.', 'Say what you feel. A simple, honest message can bring you closer.', 'Your own ideas carry weight today. Speak up in the meeting.', 'You may feel like treating yourself today.', 'Your energy is likely to be decent.'],
  ['Words matter today. A careless remark could start an argument, so pause before you reply.', 'Your partner or family may be touchy. Listen more than you talk.', 'Work may move slowly. Finish pending tasks before taking on new ones.', 'Spending may creep up without you noticing.', 'Your stomach may be a little sensitive today.'],
  ['You may feel bold and ready today. It is a good day to start what you have been putting off.', 'Make the first move. A call or a plan can be well received.', 'Your effort gets results. Pitch the idea or ask for the task you want.', 'Money from your own work looks encouraging.', 'Your energy is likely to run high.'],
  ['Home may need your attention, and you could feel a little restless.', 'Keep it gentle with family. A quiet evening works better than a serious talk.', 'It may be hard to focus. Do one thing at a time.', 'A household expense may turn up.', 'You may feel more tired than usual.'],
  ['Your mind is busy today and you may second-guess yourself.', 'Do not read too much into a late reply. Ask instead of guessing.', 'A plan may need another look before you share it.', 'Money may feel uncertain, so simple feels better.', 'Overthinking may leave your head feeling heavy.'],
  ['This can be a productive day. You may clear problems that have been hanging around.', 'Small acts of help will mean more than big words.', 'Good day to get through your backlog and beat a deadline.', 'You may manage to clear a due or get back something owed.', 'You are likely to feel strong and capable.'],
  ['Other people bring good things today. Say yes to company.', 'A warm day for love. Plan something together.', 'Teamwork pays off. A partner or client may be easy to deal with.', 'Money matters that involve others look comfortable.', 'You may feel relaxed and light.'],
  ['Things may not go to plan today. Stay calm and keep your day light.', 'Small things may upset you. Do not argue late at night.', 'Expect delays or mistakes. Check your work twice and avoid clashes with seniors.', 'Money may feel tight, and surprises are possible.', 'You may feel low on energy.'],
  ['You may feel unsure about where things are heading. Advice from someone older can help.', 'Be patient. The other person may need some space.', 'Progress may be slow. Prepare today and push tomorrow.', 'Gains may be modest today.', 'Your energy may lift as the day goes on.'],
  ['Work and duties are in focus, and your effort is likely to be seen.', 'You may be busy. A short, sweet message keeps things warm.', 'A good day for work. Take the lead and you may earn praise.', 'Earnings and work matters look steady.', 'You are likely to be busy and on your feet.'],
  ['This is one of your better days. Something you hoped for may move forward.', 'Love and friendship look happy. Meet the people you like.', 'Support comes easily. Ask for what you want.', 'Good news about money is possible.', 'Your spirits are high and your energy matches.'],
  ['You may feel like slowing down. Extra errands or costs could turn up.', 'You may want time to yourself. Say so kindly.', 'Keep expectations modest. Tidy up loose ends.', 'Expenses may be higher than usual.', 'Your sleep may be lighter than usual.']
]

/** Your birth star against today's, in one plain sentence that can follow the line above. */
export const TARAS_PLAIN = [
  'Look after yourself first and leave very big decisions for another day.',
  'Luck leans your way on money and requests.',
  'Double-check travel plans and messages before you send them.',
  'You can expect things to feel steady and comfortable.',
  'Some pushback is possible, so have a second plan ready.',
  'What you work at today is likely to get done.',
  'Avoid rushing and risky shortcuts.',
  'Friends and colleagues may be a real help.',
  'People are likely to be warm and generous with you.'
]

export const VERDICTS = {
  easy: ['Take it easy today', 'Keep plans light and be kind to yourself.'],
  mixed: ['A mixed day', 'Some things flow and some need patience.'],
  good: ['A good day', 'Most signs are on your side. Use it.'],
  great: ['A very good day', 'Everything checked is in your favour. Make the move.']
} as const

export const DASHA_LINES: Record<Graha, string> = {
  Sun: 'you may want recognition and be asked to take charge',
  Moon: 'home, family and feelings may take up more of your heart',
  Mars: 'you may have more drive, and a shorter temper',
  Mercury: 'learning, talking and business can move well',
  Jupiter: 'study, guidance and growth tend to come easier',
  Venus: 'love, comfort and creative work get more room',
  Saturn: 'progress may be slow, and patient work counts',
  Rahu: 'you may crave something new and feel restless until you try it',
  Ketu: 'you may step back from things that used to matter'
}

/** One colour per planet everywhere: on the wheel, on its character and on the clock. */
export const COLORS: Record<Graha, string> = { Sun: '#FFCF33', Moon: '#C8B8FF', Mars: '#C2331A', Mercury: '#4E9A72', Jupiter: '#E0A458', Venus: '#F7A8C4', Saturn: '#2257F5', Rahu: '#FF4A1C', Ketu: '#A9A49A' }
export const SHORT: Record<Graha, string> = { Sun: 'Su', Moon: 'Mo', Mars: 'Ma', Mercury: 'Me', Jupiter: 'Ju', Venus: 'Ve', Saturn: 'Sa', Rahu: 'Ra', Ketu: 'Ke' }
