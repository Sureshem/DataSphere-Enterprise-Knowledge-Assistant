# DataSphere – Enterprise Knowledge Assistant
# Stakeholder Map

**Project:** DataSphere – Enterprise Knowledge Assistant (EKA)  
**Document Type:** Stakeholder Map  
**Version:** 1.0  
**Status:** Proposed

---

## 1. Purpose

This document identifies the stakeholders involved in the DataSphere Enterprise Knowledge Assistant project.

It describes their roles, responsibilities, expectations and interactions with the application.

The objective is to understand who will use the assistant, who will provide organizational knowledge, and who will maintain the system.

## 2. Key Stakeholders

| Stakeholder | Role | Main Responsibility |
|---|---|---|
| Employees | Primary users | Ask questions and access organizational knowledge |
| HR Team | Knowledge provider | Maintain HR policies and employee guidelines |
| IT Support Team | Knowledge provider | Maintain technical procedures and IT documentation |
| Data Engineering Team | Knowledge provider | Maintain data engineering standards and technical guidelines |
| Data Analytics Team | Knowledge provider | Maintain reporting standards and business metric definitions |
| Managers | Business stakeholders | Provide operational guidelines and validate business requirements |
| Organization Administrator | System administrator | Manage approved documents and access permissions |
| AI Development Team | Application developers | Build, test and maintain the assistant |

## 3. Stakeholder Responsibilities

### 3.1 Employees

Employees are the primary users of DataSphere.

Their responsibilities include:

- Submit questions through the chatbot.
- Review answers provided by the assistant.
- Check the supporting source references.
- Report incorrect or incomplete answers.
- Contact the appropriate support team when information is unavailable.

### 3.2 HR Team

The HR team provides approved employee-related information.

Responsibilities include:

- Maintain employee policies.
- Provide leave and attendance guidelines.
- Maintain employee onboarding procedures.
- Review and approve HR-related knowledge documents.

### 3.3 IT Support Team

The IT support team provides technical support documentation.

Responsibilities include:

- Maintain IT troubleshooting procedures.
- Document common technical issues.
- Provide application access guidelines.
- Update technical support instructions.

### 3.4 Data Engineering Team

The Data Engineering team provides technical knowledge related to data platforms and pipelines.

Responsibilities include:

- Maintain data ingestion guidelines.
- Document Azure Data Factory procedures.
- Maintain Databricks and PySpark standards.
- Document data quality validation procedures.
- Provide pipeline troubleshooting guidelines.

### 3.5 Data Analytics Team

The Data Analytics team provides reporting and business intelligence knowledge.

Responsibilities include:

- Maintain Power BI development standards.
- Document business KPI definitions.
- Maintain reporting guidelines.
- Provide data dictionary information.
- Document dashboard validation procedures.

### 3.6 Managers

Managers represent business and operational stakeholders.

Responsibilities include:

- Identify frequently requested organizational information.
- Provide operational guidelines.
- Validate business requirements.
- Review whether the assistant supports employee needs.

### 3.7 Organization Administrator

The administrator is responsible for managing the knowledge repository.

Responsibilities include:

- Manage approved organizational documents.
- Maintain document versions.
- Control document availability.
- Coordinate document updates.
- Manage access permissions.

### 3.8 AI Development Team

The development team is responsible for building and maintaining DataSphere.

Responsibilities include:

- Develop document ingestion workflows.
- Generate document embeddings.
- Configure ChromaDB.
- Implement RAG retrieval and answer generation.
- Develop FastAPI endpoints.
- Build the Streamlit chatbot.
- Implement AI agents.
- Evaluate answer quality using the golden dataset.
- Monitor system performance and errors.

## 4. Stakeholder Interaction Flow

The following flow describes how stakeholders interact with DataSphere.

1. Knowledge owners such as HR, IT and Data Engineering prepare approved organizational documents.
2. The organization administrator manages the approved knowledge documents.
3. The AI development team processes the documents and stores searchable information in ChromaDB.
4. Employees submit questions through the Streamlit chatbot.
5. FastAPI processes the requests and invokes the RAG workflow.
6. The assistant retrieves relevant information and generates an answer.
7. Employees receive the answer with source references and a confidence indicator.
8. If information is unavailable, the assistant recommends contacting the appropriate support team.

## 5. Stakeholder Expectations

| Stakeholder | Expected Benefit |
|---|---|
| Employees | Faster access to organizational information |
| HR Team | Fewer repeated policy clarification requests |
| IT Support | Reduced repetitive technical questions |
| Data Engineering Team | Easier access to technical procedures |
| Data Analytics Team | Consistent access to reporting standards |
| Managers | Better access to operational guidelines |
| Organization Administrator | Centralized knowledge management |
| AI Development Team | Maintainable and measurable AI application |

## 6. Escalation Responsibility

When the assistant cannot provide a reliable answer, the employee should be directed to the appropriate knowledge owner or support team.

| Question Category | Suggested Escalation Team |
|---|---|
| HR policies and employee benefits | HR Team |
| Technical access and IT issues | IT Support Team |
| Data pipelines and data quality | Data Engineering Team |
| Power BI and business metrics | Data Analytics Team |
| Operational procedures | Relevant Manager |
| Document access and availability | Organization Administrator |

The assistant must not invent policy decisions or make approvals on behalf of these teams.

## 7. Assumptions

- Organizational documents are provided by authorized knowledge owners.
- Only approved documents are included in the knowledge corpus.
- Knowledge owners are responsible for validating document accuracy.
- Employees use the assistant to find information, not to replace official decision-making.
- Access restrictions must be respected when the application is extended for production use.

## 8. Conclusion

The stakeholder model ensures that DataSphere supports the needs of employees while maintaining clear responsibilities for knowledge ownership, document management, application development and escalation.

The assistant will act as a centralized access point for organizational knowledge while keeping the relevant human support teams involved when necessary.

---

**End of Stakeholder Map**