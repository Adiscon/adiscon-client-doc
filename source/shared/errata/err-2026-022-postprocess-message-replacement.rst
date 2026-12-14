:orphan:

.. only:: (winsyslog or winsyslog_j or mwagent) and errata_preview

   .. _err-2026-022-postprocess-message-replacement:

   ERR-2026-022: Post-processing may interrupt message processing when replacing the message before later rules
   ============================================================================================================

   **Status:** Scheduled

   **Publication:** Draft prepared for review

   **First published:** Pending publication

   Description
   -----------

   A Post-Process action can contain several parsing rules. When a rule writes
   its result into the message property and later rules in the same action
   still parse the original message, those later rules can read data that is no
   longer valid.

   Affected products
   -----------------

   The following released service builds are confirmed affected:

   - **WinSyslog:** ``26.11.0.778``, ``26.12.0.779``, and ``26.12.1.780``
   - **MonitorWare** **Agent:** ``26.11.0.693``, ``26.12.0.694``, and
     ``26.12.1.695``

   These are the affected releases confirmed so far. They do not establish the
   earliest affected release, and other versions may also be affected. Only
   configurations that use the feature described above are affected.

   Impact
   ------

   Configured post-processing that replaces the message before subsequent rules
   may interrupt service processing or produce incorrect output.

   How to determine whether you are affected
   -----------------------------------------

   Review your Post-Process actions. You are affected if a rule that stores its
   result in the message property is followed by further rules in the same
   action. A replacement in the final rule is not affected.

   Workarounds
   -----------

   Extract intermediate values into user properties and make replacement of the
   message the final post-processing rule, or disable the affected
   post-processing action pending an update.

   Resolution status
   -----------------

   The correction is scheduled for version 27.01. Exact service build numbers
   will be added when the release is published.

   Revision history
   ----------------

   - **December 14, 2026:** Draft prepared for review; not published.
