# chess-landing Specification

## Purpose

Define how visitors discover the instructor, compare live and recorded chess courses, and reach the shop from the responsive Persian homepage.

## Requirements

### Requirement: Persian landing page

The site SHALL serve a Persian RTL homepage at / with a light background, an unframed hero aligned with the header and inset by 6% on each side using hearo-section-photo.png, and navigation to live classes, recorded courses, instructor profile and shop.

#### Scenario: Wide screen

- **WHEN** a visitor opens the homepage above 700 CSS pixels
- **THEN** the hero occupies 88% of the page width and retains its minimum height of 56.25vw with the title and course link over the right side of the image

#### Scenario: Small screen

- **WHEN** the viewport is 700 CSS pixels wide or less
- **THEN** the image fills its inset area at 56.28vw high above its copy without distortion or horizontal overflow

### Requirement: Course choice and navigation

The page SHALL distinguish live and recorded study, use the chess photograph for courses and the staircase portrait for the instructor, and expose the shop entry.

#### Scenario: Choose a course format

- **WHEN** a visitor chooses either course format in the menu or selector
- **THEN** its description and matching next step appear with a programmatically indicated selection

#### Scenario: Pending information

- **WHEN** a visitor requests unpublished schedules, lessons or products
- **THEN** the page explains availability in a dismissible dialog without accepting orders or registrations

### Requirement: Accessible interaction

Interactive elements SHALL be keyboard operable with visible focus and respect reduced motion.

#### Scenario: Keyboard and motion preferences

- **WHEN** a visitor requests reduced motion and navigates with a keyboard
- **THEN** transitions are disabled and the menu, selector and dialogs remain usable
