:orphan:

.. only:: (winsyslog or winsyslog_j or mwagent or rsyslog) and errata_preview

   .. _err-2026-032-cached-event-property-names:

   ERR-2026-032: Normalized event properties may prevent cached events from being replayed
   =======================================================================================

   **Status:** Scheduled

   **Publication:** Draft prepared for review

   **First published:** Pending publication

   Description
   -----------

   Normalize Event can create property names that contain spaces, markup
   characters or very long names. When an action caches such an event on disk,
   the cached record cannot be read back and the event is discarded during
   replay.

   Affected products
   -----------------

   The following released service builds are confirmed affected:

   - **WinSyslog:** ``26.11.0.778``, ``26.12.0.779``, and ``26.12.1.780``
   - **MonitorWare** **Agent:** ``26.11.0.693``, ``26.12.0.694``, and
     ``26.12.1.695``
   - **rsyslog Windows Agent:** ``26.11.0.357``, ``26.12.0.358``, and
     ``26.12.1.359``

   These are the affected releases confirmed so far. They do not establish the
   earliest affected release, and other versions may also be affected. Only
   configurations that use the feature described above are affected.

   Impact
   ------

   Affected cached events may be lost during replay, leaving gaps in collected
   or forwarded records.

   How to determine whether you are affected
   -----------------------------------------

   You are affected if Normalize Event creates property names other than short
   names made of letters, digits, underscores, hyphens or periods, and an
   action that receives those events uses disk caching.

   Workarounds
   -----------

   Until an update is available, use short ASCII property names beginning with
   a letter or underscore and containing only letters, digits, underscores,
   hyphens or periods. Keep names under 128 characters and retain original
   source records where possible.

   After updating, update receiving agents before forwarding events with newly
   supported property names; older receiving versions cannot preserve those
   fields. Drain affected caches before downgrading and retain backups.

   Resolution status
   -----------------

   The correction is scheduled for version 27.01. Exact service build numbers
   will be added when the release is published.

   Revision history
   ----------------

   - **December 14, 2026:** Draft prepared for review; not published.
