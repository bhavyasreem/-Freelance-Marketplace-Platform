from django.urls import path
import views

urlpatterns = [
    # Module 1: Freelancer Management
    path('freelancers/add/', views.freelancer_add, name='freelancer_add'),
    path('freelancers/', views.freelancers_list, name='freelancers_list'),
    path('freelancers/update/<int:id>/', views.freelancer_update, name='freelancer_update'),
    path('freelancers/delete/<int:id>/', views.freelancer_delete, name='freelancer_delete'),

    # Module 2: Client Management
    path('clients/add/', views.client_add, name='client_add'),
    path('clients/', views.clients_list, name='clients_list'),
    path('clients/update/<int:id>/', views.client_update, name='client_update'),
    path('clients/delete/<int:id>/', views.client_delete, name='client_delete'),

    # Module 3: Project Management
    path('projects/add/', views.project_add, name='project_add'),
    path('projects/', views.projects_list, name='projects_list'),
    path('projects/update/<int:id>/', views.project_update, name='project_update'),
    path('projects/delete/<int:id>/', views.project_delete, name='project_delete'),

    # Module 4: Bid Management
    path('bids/add/', views.bid_add, name='bid_add'),
    path('bids/', views.bids_list, name='bids_list'),
    path('bids/update/<int:id>/', views.bid_update, name='bid_update'),
    path('bids/delete/<int:id>/', views.bid_delete, name='bid_delete'),

    # Module 5: Contract Management
    path('contracts/add/', views.contract_add, name='contract_add'),
    path('contracts/', views.contracts_list, name='contracts_list'),
    path('contracts/update/<int:id>/', views.contract_update, name='contract_update'),
    path('contracts/delete/<int:id>/', views.contract_delete, name='contract_delete'),
]
