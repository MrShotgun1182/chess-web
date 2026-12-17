# Chess Web — Software Requirements Specification

**Version 1.0 · Product scope**

The website introduces امیرمحمد حمیدی and helps visitors choose between live online chess classes, recorded courses and chess products. This document defines the first release. It does not prescribe page layouts, data models or third-party providers.

## 1. Landing page and photography

The landing page shall give visitors a clear route to each of the four areas below. A visitor shall be able to distinguish a scheduled live class from a recording before choosing a course.

Use the owner-designated [Hero Section Photo](../static/landing/hearo-section-photo.png) for the opening section. Reserve [personal photo 1](../static/landing/landingpage-person-photo1.png) and [personal photo 2](../static/landing/landingpage-person-photo2.png) for other sections of the landing page. Their exact placement remains open.

**Acceptance** — A visitor can reach all four areas from the landing page. The opening section uses the designated hero image, and the two supporting photographs appear elsewhere on the page.

## 2. Functional requirements

### FR-01 — Instructor profile

The site shall display the full name امیرمحمد حمیدی and a short biography supplied or approved by the instructor.

**Acceptance** — A visitor can read the approved biography and identify whose courses the site offers. Any published titles or achievements match the approved material.

### FR-02 — Live online courses

The site shall identify courses taught in real time by the instructor in a virtual classroom. For each offering, visitors shall be able to read a description, see the session schedule with its time zone or an explicit indication that dates are pending, and find out how to enroll. Enrolled learners shall receive instructions for joining scheduled sessions.

**Acceptance** — A visitor can identify a live course and its enrollment process. Once a session is scheduled, an enrolled learner can determine when and how to join it.

### FR-03 — Recorded courses

The site shall publish prerecorded chess lessons organized by course. Learners shall be able to review a course description and lesson list, select an available lesson and play the recording on the site without attending a scheduled session.

**Acceptance** — A learner with access to a published course can select and play a lesson at a time of their choosing. The course is clearly labeled as recorded. “Offline” here means prerecorded and on demand. Downloadable files are not assumed.

### FR-04 — Chess shop

The site shall list chess-related products for sale. Visitors shall be able to view a product’s name, description, price and availability and initiate a purchase for an available item. The purchase process shall identify the selected product and explain the next step to the buyer.

**Acceptance** — A buyer can select an available product and follow the ordering instructions for that item. An unavailable item is clearly marked and cannot be ordered as available.

## 3. Decisions still open

These choices affect implementation and are not confirmed release requirements.

- **Live courses** — Enrollment channel, payment terms, virtual classroom provider and delivery of joining instructions.
- **Recorded courses** — Free or paid access, sign-in requirements, video hosting and access duration.
- **Shop** — On-site checkout or assisted ordering, payment method, delivery options and order confirmation.

## 4. Technical baseline

Follow the [Django architecture guide](django-architecture-guide-v3.md) and repository-local Codex skills.
The development stack runs Django with PostgreSQL and builds Tailwind CSS separately.
GET /health/ reports process liveness without reading the database.
