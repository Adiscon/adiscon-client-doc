:orphan:

.. only:: (winsyslog or winsyslog_j or mwagent or eventreporter) and errata_preview

   .. _err-2026-036-mail-subject-line-breaks:

   ERR-2026-036: Event content can alter outgoing email notification headers
   =========================================================================

   **Status:** Scheduled

   **Publication:** Draft prepared for review

   **First published:** Pending publication

   Description
   -----------

   When a Send Email subject contains event properties, line breaks in that
   event data are kept in the subject. They can add or change email headers.

   Affected products
   -----------------

   The following released service builds are confirmed affected:

   - **WinSyslog:** ``26.11.0.778``, ``26.12.0.779``, and ``26.12.1.780``
   - **MonitorWare** **Agent:** ``26.11.0.693``, ``26.12.0.694``, and
     ``26.12.1.695``
   - **EventReporter:** ``26.11.0.613``, ``26.12.0.614``, and ``26.12.1.615``

   These are the affected releases confirmed so far. They do not establish the
   earliest affected release, and other versions may also be affected. Only
   configurations that use the feature described above are affected.

   Impact
   ------

   Specially formatted event content can change notification headers or the
   displayed message structure, reducing the reliability of email alerts.

   How to determine whether you are affected
   -----------------------------------------

   You are affected if the Subject of a Send Email action contains event
   property placeholders.

   Workarounds
   -----------

   Use a fixed Subject without event-property placeholders until a corrected
   build is available.

   Resolution status
   -----------------

   The correction is scheduled for version 27.01. Exact service build numbers
   will be added when the release is published.

   Revision history
   ----------------

   - **December 14, 2026:** Draft prepared for review; not published.
