# Video Max

## 1. Executive Summary

Video Max is a private video management platform open to the general public, where any user can register, upload, and organize their personal video library. The platform automatically generates synchronized transcriptions for every uploaded video using OpenAI Whisper, enabling an interactive viewing experience where users can read the content alongside the video and jump to any moment by clicking a transcription segment. Every video and its transcription belongs exclusively to the user who uploaded it, ensuring complete privacy.

The platform focuses on flexible personal organization through a user-defined category and tag system. Users create categories and tags freely to structure their library in whatever way makes sense for them, and can filter and search their content by title, category, or tag. This combination of intelligent transcription, intuitive navigation, and flexible organization makes Video Max a self-contained tool for anyone who regularly works with video content.

Video Max is built with a React frontend, a Python backend, and a PostgreSQL database. Videos are stored locally on the server, and transcriptions are generated asynchronously so that the upload experience remains fast and responsive.

---

## 2. Problem and Opportunity

**The Problem**

**Finding specific moments in long videos is frustrating**
- Users must scrub through timelines blindly to locate a specific topic or quote
- No searchable text layer exists over video content by default
- Rewatching entire recordings to find a single segment wastes significant time

**Managing a growing personal video library is chaotic**
- Files spread across different folders with inconsistent naming conventions
- No unified interface to browse, filter, or search personal videos in one place
- No structured way to group videos by project, topic, or theme

**Transcription tools are fragmented and disconnected from playback**
- Transcription services produce static files with no interactivity
- Generated transcripts are disconnected from the video player
- Copying timestamps manually to navigate a video is tedious and error-prone

**The Opportunity**

Video Max solves these problems by embedding automated transcription directly into the viewing experience. Every uploaded video gets a synchronized, interactive transcript — clicking any segment seeks the video to that exact moment. The platform provides a centralized personal library with custom categories and tags, so users can organize content exactly as they see fit. The result is a single tool that replaces a fragmented workflow of separate storage, transcription, and playback tools.

---

## 3. Target Audience

### Primary Users

**Casual Content Organizer**
- Uploads personal or professional videos to keep them centralized and searchable
- Creates custom categories (e.g., "Work", "Family", "Tutorials") to structure their library
- Uses transcriptions primarily to quickly locate specific moments without rewatching

**Researcher or Student**
- Uploads lecture recordings, interviews, or educational videos for later review
- Heavily uses the transcription viewer to skim content and jump to relevant sections
- Tags videos by topic or subject to build a searchable personal knowledge base

**Professional or Team Lead**
- Uploads meeting recordings, presentations, or internal training materials
- Relies on transcription accuracy and timestamp navigation to revisit specific decisions or discussions
- Organizes content by project or team using categories and tags

### Behavioral Profile
- Comfortable with web-based applications; no technical expertise required
- Uploads videos periodically but returns regularly to review, search, and navigate content
- Values privacy: expects their content to be accessible only to themselves

---

## 4. Objectives

**Deliver seamless video upload and automated transcription**
- 90% of uploaded videos (MP4/MOV, ≤ 2 GB) complete transcription within 10 minutes of upload completion
- Processing pipeline starts automatically within 30 seconds of a successful upload

**Enable intuitive navigation through interactive transcripts**
- 100% of transcription segments are clickable and seek the video within ±1 second of the target timestamp
- Active transcription segment highlights within 500ms of the playback position entering its time range

**Provide a well-organized personal video library**
- Users can filter their library by title, category, and tag with results appearing within 1 second for libraries up to 10,000 videos
- Users can assign or update a video's category and tags within 3 clicks from the library view

**Ensure platform reliability and data privacy**
- Zero cross-user data leakage — no user can access another user's videos, metadata, or transcriptions
- Video upload success rate of 99% for files within the stated size and format limits

---

## 5. User Stories

### F01. Landing Page
- As a visitor, I want to see a public landing page so that I can understand what Video Max offers before registering
- As a visitor, I want to see "Sign Up" and "Log In" buttons on the landing page so that I can quickly access registration or login

### F02. Authentication System
- As a visitor, I want to register with my email and password so that I can create my account on Video Max
- As a registered user, I want to log in with my email and password so that I can access my private library
- As a logged-in user, I want to log out so that my session is closed securely
- As a user who forgot my password, I want to receive a password reset link by email so that I can recover my account

### F03. Video Upload
- As a user, I want to select or drag a video file (MP4 or MOV) into an upload area so that I can add it to my library
- As a user, I want to see the upload progress with the filename and percentage so that I know when the upload will complete
- As a user, I want to add a title and optionally assign a category and tags during upload so that my video is organized from the start
- As a user, I want to be notified when my upload is complete and processing has started so that I know what to expect next

### F04. Background Processing
- As the system, I want to automatically extract audio from uploaded videos so that it can be sent to OpenAI Whisper for transcription
- As the system, I want to generate timestamped transcription segments for each video so that users can interactively navigate the content
- As a user, I want to see the processing status of my video (Pending, Processing, Ready, Failed) so that I know when the video is available to watch

### F05. Category Management
- As a user, I want to create a new category with a custom name so that I can group related videos
- As a user, I want to list all my categories so that I can see how my library is organized
- As a user, I want to rename an existing category so that I can update my organizational structure
- As a user, I want to delete a category so that I can remove groupings I no longer need

### F06. Tag Management
- As a user, I want to create a new tag with a custom name so that I can label videos with keywords
- As a user, I want to list all my tags so that I can review my tagging vocabulary
- As a user, I want to rename a tag so that I can fix or update a label across all associated videos
- As a user, I want to delete a tag so that I can clean up unused labels

### F07. Video Library
- As a user, I want to see all my uploaded videos in a browsable view so that I can navigate my library
- As a user, I want to search my library by video title so that I can quickly find a specific video
- As a user, I want to filter my library by category and by tag so that I can browse organized subsets of my content
- As a user, I want to edit a video's title, category, and tags after upload so that I can update its metadata at any time
- As a user, I want to delete a video from my library so that I can remove content I no longer need
- As a user, I want to see each video's processing status, duration, and upload date in the library so that I have useful context at a glance

### F08. Video Player
- As a user, I want to play my video in an embedded player on the platform so that I do not need to download it to watch it
- As a user, I want to control the playback speed so that I can consume content at my preferred pace
- As a user, I want to download my video file so that I can save a local copy
- As a user, I want standard player controls (play/pause, seek bar, volume, fullscreen) so that I have a familiar viewing experience

### F09. Transcription Viewer
- As a user, I want to see the full transcription of my video alongside the player so that I can read along while watching
- As a user, I want to click on any transcription segment to jump the video to that exact timestamp so that I can navigate the video through its content
- As a user, I want the currently playing segment to be highlighted in the transcription panel so that I can follow along without losing my place

---

## 6. Functionalities

### F01. Landing Page

**Capabilities:**
- Single public page, no authentication required
- Contains: platform name and tagline, feature highlights (upload, transcription, organization), and two call-to-action buttons: "Sign Up" and "Log In"
- Responsive layout supporting desktop and mobile viewports

**Experience:**
- User arrives at the root URL (`/`) and sees the Video Max landing page
- The page presents the platform brand, a brief description of its value, and visual highlights of key features
- "Sign Up" navigates to `/register`; "Log In" navigates to `/login`
- If the user already has a valid session, accessing `/` redirects to `/library`

---

### F02. Authentication System

**Capabilities:**
- Email: valid format required (RFC 5321), max 255 characters, must be unique in the system
- Password: minimum 8 characters, at least 1 uppercase letter, 1 lowercase letter, and 1 number
- Session: JWT token with 7-day expiration, stored in an HTTP-only cookie
- Password reset: email link valid for 1 hour; single-use token invalidated after use

**Experience:**
- **Registration:** User fills out email and password fields and clicks "Create Account". On success, redirected to `/library`. Email confirmation is not required.
- **Login:** User fills out email and password and clicks "Log In". On success, redirected to `/library`. A "Forgot password?" link is visible below the form.
- **Password Reset:** User enters their email on the forgot-password page, receives a reset link, clicks it, enters a new password, and is redirected to the login page with a success message.
- **Logout:** Clicking "Log Out" clears the session cookie and redirects to `/login`.

**Error Handling:**
- Invalid email format on registration: "Enter a valid email address."
- Email already registered: "This email is already in use."
- Wrong credentials on login: "Incorrect email or password."
- Password does not meet requirements: "Password must be at least 8 characters and include uppercase, lowercase, and a number."
- Expired password reset link: "This link has expired. Request a new password reset."

---

### F03. Video Upload

**Provides:**
- Video file path on disk, title, format (MP4/MOV), file size in bytes, duration in seconds, upload date (consumed by F04)
- Video metadata: title, file size, duration, upload date (consumed by F07)

**Core Scope:**
- File selection or drag-and-drop, upload with real-time progress, title input, automatic processing trigger on completion

**Full Scope additions:**
- Category and tag assignment during the upload form

**Capabilities:**
- Accepted formats: MP4 (.mp4), MOV (.mov)
- Maximum file size: 2 GB per video
- Title: required, 1–200 characters; pre-filled with the original file name
- Upload via multipart form with chunked transfer
- Storage: local filesystem organized by user ID subdirectory
- Category assignment: zero or one category per video
- Tag assignment: zero or more tags per video

**Experience:**
- User navigates to the Upload page (`/upload`) via the library header button
- User selects a file via file picker or drags it into the drop zone; unsupported formats and oversized files are rejected immediately with an inline error
- Title field pre-fills with the original file name and is editable before submission
- User may optionally select an existing category from a dropdown and add tags (existing options shown; typing creates a new tag inline)
- User clicks "Upload"; a progress bar shows the filename and real-time percentage
- On completion, a toast notification reads: "Upload complete. Your video is now being processed."
- User is redirected to the library where the new video appears with status "Pending" or "Processing"

**Error Handling:**
- Unsupported format: "Only MP4 and MOV files are accepted."
- File exceeds size limit: "File exceeds the 2 GB limit."
- Upload interrupted mid-transfer: "Upload failed. Please check your connection and try again."
- Empty title on submit: "Video title is required."
- Server error during file save: "Could not save your video. Please try again."

---

### F04. Background Processing

**Consumes:**
- F03: video file path on disk, format (MP4/MOV)

**Provides:**
- Transcription segments: segment text, start timestamp (seconds), end timestamp (seconds), detected language ISO 639-1 code (consumed by F09)
- Video processing status: Pending / Processing / Ready / Failed (consumed by F07, F08)

**Core Scope:**
- Audio extraction from the video file, OpenAI Whisper API call, segment parsing and storage in PostgreSQL, status tracking throughout the pipeline

**Full Scope additions:**
- Automatic retry on transient Whisper API errors: up to 3 attempts with exponential backoff (2s, 4s, 8s delays)

**Capabilities:**
- Pipeline steps: extract audio → call Whisper API → parse timestamped response → insert segments → set status to Ready
- Transcription SLA: 90% of videos complete within 10 minutes of upload
- Maximum supported video length: 120 minutes
- Segments stored per video: segment index, text, start_time (float, seconds), end_time (float, seconds), language code
- Status values: `pending` (just uploaded, awaiting pipeline start), `processing` (pipeline actively running), `ready` (transcription complete and available), `failed` (unrecoverable error after retries)
- Status polling: frontend polls the video status endpoint every 10 seconds when status is pending or processing

**Experience:**
- Processing starts automatically within 30 seconds of upload completion with no user action required
- The library and video detail page reflect status changes without a full page reload (via polling)
- Each video in the library displays a status badge: "Pending", "Processing", "Ready", or "Failed"
- When status is Failed, the badge includes a "Retry" button that re-triggers the pipeline from the audio extraction step

**Error Handling:**
- Whisper API timeout or rate limit after 3 retries: status set to Failed; badge message: "Transcription failed. Click Retry to try again."
- Corrupt or unreadable audio track: status set to Failed: "Could not extract audio from this video. Try re-uploading."
- Video file not found at expected path: status set to Failed: "Video file is missing. Please re-upload."
- Database write failure during segment insertion: all segment inserts rolled back, status set to Failed: "Transcription could not be saved. Please retry."

---

### F05. Category Management

**Provides:**
- Category list with ID and name (consumed by F07)

**Capabilities:**
- Category name: 1–100 characters, must be unique per user (case-insensitive)
- Maximum 200 categories per user
- Categories are user-scoped: not visible to or shareable with other users
- Deleting a category removes the association from all videos but does not delete those videos

**Experience:**
- Accessible at `/categories` via a sidebar or settings menu
- Page lists all user categories in alphabetical order
- "New Category" button opens an inline form with a name field; pressing Enter or clicking "Save" creates the category
- Clicking a category name activates inline editing; pressing Enter or clicking outside saves the change
- A trash icon beside each category triggers a confirmation dialog: "Delete 'Category Name'? This will remove it from all your videos." — "Delete" confirms, "Keep" dismisses

---

### F06. Tag Management

**Provides:**
- Tag list with ID and name (consumed by F07)

**Capabilities:**
- Tag name: 1–50 characters, must be unique per user (case-insensitive)
- Maximum 500 tags per user
- Tags are user-scoped: not visible to or shareable with other users
- Deleting a tag removes the association from all videos but does not delete those videos

**Experience:**
- Accessible at `/tags` via a sidebar or settings menu
- Page displays all user tags in alphabetical order as a sortable list
- "New Tag" button opens an inline form; pressing Enter or clicking "Save" creates the tag
- Clicking a tag name activates inline editing; pressing Enter or clicking outside saves the change
- A trash icon triggers a confirmation dialog: "Delete tag 'tag-name'? This will remove it from all your videos." — "Delete" confirms, "Keep" dismisses

---

### F07. Video Library

**Consumes:**
- F03: video metadata (title, file size, duration, upload date)
- F04: video processing status (Pending / Processing / Ready / Failed)
- F05: category list with ID and name
- F06: tag list with ID and name

**Capabilities:**
- Display modes: grid view (thumbnail cards) and list view (table rows), togglable by the user
- Search: case-insensitive substring match on title; results update within 1 second for libraries up to 10,000 videos
- Filter by category: single-select dropdown (one category at a time, or "All")
- Filter by tags: multi-select (videos must have all selected tags)
- Filters and title search can be combined simultaneously
- Editable fields per video: title (1–200 chars), category (one or none), tags (zero or more)
- Sort options: upload date newest first (default), title A–Z, duration ascending
- Deletion: permanently removes video file from disk and all associated database records (metadata, transcription segments); the video URL becomes inaccessible

**Experience:**
- Default view: grid of video cards sorted by newest upload date
- Each card shows: video thumbnail (auto-generated from frame at 5 seconds), title, status badge, duration, upload date, assigned category and tags
- Search bar at the top filters cards in real time as the user types
- Category dropdown and tag multi-select appear as filter controls beside the search bar
- "Edit" button on a card opens a modal with editable title, category dropdown, and tag multi-select; "Save" applies changes and the card reflects updated values immediately
- "Delete" button opens a confirmation dialog: "Permanently delete '[Title]'? This cannot be undone." — "Delete" confirms, "Cancel" dismisses
- Clicking the video thumbnail or title navigates to the video detail page at `/video/:id`
- An "Upload" button in the header navigates to `/upload`

---

### F08. Video Player

**Consumes:**
- F04: video processing status (Pending / Processing / Ready / Failed)

**Provides:**
- Current playback position in seconds and seek command handler (consumed by F09)

**Capabilities:**
- Playback formats: MP4, MOV served via direct file URL from local storage
- Speed options: 0.5×, 0.75×, 1×, 1.25×, 1.5×, 2×
- Standard controls: play/pause, seek bar with current time and total duration display, volume with mute toggle, fullscreen
- Download: direct browser download of the original video file
- Access control: video file URL is protected; requests from non-owners return HTTP 403

**Experience:**
- Video detail page at `/video/:id` shows the player on the upper half and the transcription panel below (desktop: side by side; mobile: transcription in a tab below the player)
- If video status is Pending or Processing, the player area shows a placeholder with the current status badge and the message: "Your video is being processed. This may take a few minutes." — status updates every 10 seconds via polling
- If video status is Failed, the player area shows: "Transcription failed for this video." with a "Retry Transcription" button
- If video status is Ready, the player loads and is ready to play (does not autoplay)
- Speed selector is a dropdown in the player controls bar labeled with the current speed (e.g., "1×")
- A "Download" icon button in the controls bar triggers a file download of the original video

---

### F09. Transcription Viewer

**Consumes:**
- F04: transcription segments (text, start timestamp, end timestamp, detected language code)
- F08: current playback position in seconds and seek command handler

**Capabilities:**
- Displays all transcription segments in sequential order
- Each segment shows: timestamp label formatted as `HH:MM:SS` and segment text
- Active segment: the segment whose start_time ≤ current playback position < end_time is highlighted
- Highlight updates within 500ms of the playback position entering a new segment's range
- Clicking any segment triggers a seek to that segment's start_time via F08's seek handler
- Auto-scroll: the panel scrolls automatically to keep the active segment visible during continuous playback
- Detected language displayed as a badge at the top of the panel (e.g., "Language: Portuguese")
- Panel is fully scrollable with no segment limit

**Experience:**
- Transcription panel appears beside the player on desktop and in a tab below the player on mobile
- Active segment is highlighted with a distinct background color and kept in the viewport automatically
- Clicking a non-active segment immediately seeks the video and highlights the clicked segment
- While the video status is Pending or Processing, the panel shows: "Transcription is being generated. This may take a few minutes."
- If transcription failed, the panel shows: "Transcription is not available for this video."

---

## 7. Out of Scope

**Multi-user collaboration:**
- Sharing videos with other users or making videos public
- Collaborative notes or comments on videos
- Public video pages accessible without login

**Advanced video editing:**
- Trimming, cutting, or merging videos within the platform
- Adding or editing subtitles or captions manually
- Watermarking or exporting modified video files

**Content management at scale:**
- Bulk upload of multiple videos simultaneously
- Storage quotas, usage dashboards, or billing
- CDN integration or adaptive bitrate streaming (HLS/DASH)

**Extended organization features:**
- Playlists or ordered collections of videos
- Nested categories (subcategories or folder hierarchy)
- Bulk editing of category or tag assignments across multiple videos at once

**Analytics and reporting:**
- View count tracking or watch-time analytics
- Completion rate or engagement metrics
- Export of transcription data to external formats (SRT, VTT, PDF, DOCX)

**Third-party integrations:**
- OAuth login (Google, GitHub, etc.)
- Integration with external cloud storage (AWS S3, Google Drive, Dropbox)
- Embedding videos in external sites via iframe or embed code

---

## 8. Dependency Graph

| # | Feature | Priority | Dependencies |
|---|---------|----------|--------------|
| F01 | Landing Page | 2 | None |
| F02 | Authentication System | 1 | None |
| F03 | Video Upload | 1 | F02 |
| F05 | Category Management | 2 | F02 |
| F06 | Tag Management | 2 | F02 |
| F04 | Background Processing | 1 | F03 |
| F07 | Video Library | 1 | F03, F04, F05, F06 |
| F08 | Video Player | 1 | F04 |
| F09 | Transcription Viewer | 1 | F04, F08 |

### Foundation Features
These features set up shared project infrastructure. In a greenfield project they must be implemented sequentially before or alongside any feature that depends on them:
- **F02 Authentication System** — scaffolds the Python backend API (framework setup, ORM initialization, PostgreSQL schema, JWT middleware), establishes protected vs. public routing in the React frontend, and defines the base application structure that all subsequent features build on

### Execution Waves
Features within the same wave can be built in parallel. A wave starts only after every feature in earlier waves is complete.

**Note:** Foundation features (see "Foundation Features" above) cannot run in parallel in a greenfield project even if they appear together in a wave — they share scaffolding files and must be implemented sequentially until the base is in place.

- **Wave 1**: F02, F01
- **Wave 2**: F03, F05, F06
- **Wave 3**: F04
- **Wave 4**: F07, F08
- **Wave 5**: F09

### Priority levels
- **1** = Essential — product does not work without it
- **2** = Important — significant value addition
- **3** = Desirable — incremental improvement

```mermaid
graph TD
  F02[Auth] --> F03[Upload]
  F02 --> F05[Categories]
  F02 --> F06[Tags]
  F03 --> F04[Processing]
  F03 --> F07[Library]
  F04 --> F07
  F05 --> F07
  F06 --> F07
  F04 --> F08[Player]
  F04 --> F09[Transcription]
  F08 --> F09
```

---

## 9. Acceptance Criteria

### F01. Landing Page
- [ ] Accessing `/` without a session renders the landing page with the platform name, feature highlights, and "Sign Up" and "Log In" buttons
- [ ] "Sign Up" navigates to `/register`; "Log In" navigates to `/login`
- [ ] Accessing `/` with a valid session redirects the user to `/library`

### F02. Authentication System
- [ ] A new user can register with a valid email and password meeting requirements and is redirected to `/library` on success
- [ ] Attempting to register with an already-used email returns: "This email is already in use."
- [ ] Attempting to register with a password that does not meet requirements returns the appropriate validation message
- [ ] A registered user can log in with correct credentials and is redirected to `/library`
- [ ] Logging in with incorrect credentials returns: "Incorrect email or password."
- [ ] A logged-in user can log out; subsequent access to a protected route redirects to `/login`
- [ ] A valid password reset link (within 1 hour) allows the user to set a new password and log in with it
- [ ] An expired password reset link returns: "This link has expired. Request a new password reset."

### F03. Video Upload
- [ ] A user can upload an MP4 or MOV file up to 2 GB with a real-time progress bar showing filename and percentage
- [ ] Attempting to upload a file larger than 2 GB immediately shows: "File exceeds the 2 GB limit."
- [ ] Attempting to upload an unsupported format (e.g., AVI, MKV) immediately shows: "Only MP4 and MOV files are accepted."
- [ ] Submitting the upload form without a title shows: "Video title is required."
- [ ] On successful upload, the user sees a success toast and the video appears in the library with status "Pending" or "Processing"

### F04. Background Processing
- [ ] Within 30 seconds of a successful upload, the video status changes from "Pending" to "Processing" without a page reload
- [ ] 90% of videos ≤ 2 GB complete transcription and reach "Ready" status within 10 minutes of upload
- [ ] After processing completes, the status badge updates to "Ready" in the library and video detail page without a full page reload
- [ ] A failed video shows the "Failed" status badge with a "Retry" button; clicking it re-triggers the pipeline and transitions the status back to "Processing"
- [ ] After a successful retry, the video transitions through "Processing" to "Ready" with a full set of transcription segments stored

### F05. Category Management
- [ ] A user can create a category with a unique name of 1–100 characters
- [ ] Attempting to create a duplicate category name (case-insensitive) returns a validation error
- [ ] Renaming a category updates its name everywhere it appears (library cards, filter dropdown, video edit modal)
- [ ] Deleting a category removes it from the category list and disassociates it from all previously tagged videos without deleting those videos
- [ ] Attempting to create more than 200 categories returns an error

### F06. Tag Management
- [ ] A user can create a tag with a unique name of 1–50 characters
- [ ] Attempting to create a duplicate tag name (case-insensitive) returns a validation error
- [ ] Renaming a tag updates its name everywhere it appears (library cards, tag filter, video edit modal)
- [ ] Deleting a tag removes it from the tag list and disassociates it from all previously tagged videos without deleting those videos
- [ ] Attempting to create more than 500 tags returns an error

### F07. Video Library
- [ ] The library displays all of the authenticated user's videos with title, status badge, duration, upload date, category, and tags
- [ ] Searching by title filters the library in real time; results appear within 1 second for up to 10,000 videos
- [ ] Filtering by category shows only videos assigned to that category
- [ ] Filtering by one or more tags shows only videos that have all selected tags
- [ ] Combining title search and category/tag filters returns the correct intersection of results
- [ ] Editing a video's title, category, or tags via the edit modal saves correctly and the library card reflects updated values immediately
- [ ] Deleting a video removes it from the library, deletes the file from disk, removes all transcription records, and the video URL returns 404
- [ ] A user cannot see, search, or access another user's videos

### F08. Video Player
- [ ] A video with "Ready" status plays in the embedded player with working play/pause, seek bar, volume, and fullscreen controls
- [ ] The speed selector offers 0.5×, 0.75×, 1×, 1.25×, 1.5×, 2× and changes playback speed immediately upon selection
- [ ] The "Download" button triggers a browser download of the original video file
- [ ] A video with "Pending" or "Processing" status shows a placeholder with the current status and an estimated wait message instead of the player
- [ ] Accessing another user's video URL or video file URL directly returns HTTP 403

### F09. Transcription Viewer
- [ ] The transcription panel displays all segments in order, each with a formatted timestamp label and segment text
- [ ] The detected language badge is visible at the top of the panel
- [ ] Clicking any segment seeks the video to that segment's start timestamp within ±1 second
- [ ] The currently playing segment is highlighted within 500ms of the playback position entering its time range
- [ ] The panel auto-scrolls to keep the active segment in view during continuous playback
- [ ] When transcription is not yet available (Pending/Processing), the panel shows: "Transcription is being generated. This may take a few minutes."
- [ ] When transcription failed, the panel shows: "Transcription is not available for this video."

### Cross-Feature Integration
- [ ] After a successful upload (F03), the background processor (F04) receives the correct video file path and format and begins transcription automatically within 30 seconds
- [ ] After upload completes (F03), the new video appears in Video Library (F07) with the correct title, file size, duration, and upload date
- [ ] Processing status updated by F04 (Processing → Ready) is reflected in Video Library (F07) without a full page reload
- [ ] A video marked "Ready" by F04 loads and plays correctly in Video Player (F08)
- [ ] Categories created in Category Management (F05) appear in Video Library (F07) filter dropdown and video edit modal
- [ ] Tags created in Tag Management (F06) appear in Video Library (F07) tag filter and video edit modal
- [ ] Transcription segments generated by F04 display correctly in Transcription Viewer (F09) with timestamps that match the video's actual audio
- [ ] Clicking a segment in Transcription Viewer (F09) triggers a seek in Video Player (F08) and the video resumes from the correct timestamp
