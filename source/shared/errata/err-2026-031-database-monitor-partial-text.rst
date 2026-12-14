:orphan:

.. only:: (mwagent) and errata_preview

   .. _err-2026-031-database-monitor-partial-text:

   ERR-2026-031: Database Monitor property output may include unintended data
   ==========================================================================

   **Status:** Scheduled

   **Publication:** Draft prepared for review

   **First published:** Pending publication

   Description
   -----------

   When certain text values are processed, the stored length can exceed the
   actual content. A property that selects part of such a value can then
   include unrelated data.

   Affected products
   -----------------

   The following released service builds are confirmed affected:

   - **MonitorWare** **Agent:** ``26.11.0.693``, ``26.12.0.694``, and
     ``26.12.1.695``

   These are the affected releases confirmed so far. They do not establish the
   earliest affected release, and other versions may also be affected. Only
   configurations that use the feature described above are affected.

   Impact
   ------

   Certain text field values can cause unintended data from process memory to
   appear in monitoring output.

   How to determine whether you are affected
   -----------------------------------------

   You are affected if Database Monitor output uses properties that select only
   part of a text field, for example by position.

   Workarounds
   -----------

   Avoid selecting portions of Database Monitor text properties until a
   corrected build is available. Where database actions directly store those
   properties, temporarily disable that output path or retain source records
   for later collection.

   Resolution status
   -----------------

   The correction is scheduled for version 27.01. Exact service build numbers
   will be added when the release is published.

   Revision history
   ----------------

   - **December 14, 2026:** Draft prepared for review; not published.
