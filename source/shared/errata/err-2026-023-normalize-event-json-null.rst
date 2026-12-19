:orphan:

.. only:: (winsyslog or winsyslog_j or mwagent or rsyslog) and errata_preview

   .. _err-2026-023-normalize-event-json-null:

   ERR-2026-023: Normalize Event may interrupt message processing for certain JSON arrays
   ======================================================================================

   **Status:** Scheduled

   **Publication:** Draft prepared for review

   **First published:** Pending publication

   Description
   -----------

   When Normalize Event flattens JSON or CEE content, an array that contains a
   null element is not handled correctly. Valid incoming JSON of this form can
   stop the service.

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

   Certain incoming event content can stop the service and interrupt message
   processing when the affected normalization configuration is enabled.

   How to determine whether you are affected
   -----------------------------------------

   You are affected if a Normalize Event action processes JSON or CEE input
   from sources that can send arrays with null elements.

   Workarounds
   -----------

   Until an updated build is available, disable the affected Normalize Event
   action for untrusted JSON input or route that input through a ruleset that
   does not perform the affected normalization. Assess the effect on downstream
   rules that depend on normalized fields.

   Resolution status
   -----------------

   The correction is scheduled for version 27.01. Exact service build numbers
   will be added when the release is published.

   Revision history
   ----------------

   - **December 14, 2026:** Draft prepared for review; not published.
